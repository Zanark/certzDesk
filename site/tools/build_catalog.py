"""Validate provider manifests and maintain the priced README catalogue."""

import argparse
import json
import posixpath
import re
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path
from urllib.parse import urlsplit


ROOT = Path(__file__).resolve().parents[2]
START = "<!-- CATALOGUE:START -->"
END = "<!-- CATALOGUE:END -->"
KINDS = {
    "professional_certification": "Professional certification",
    "knowledge_certificate": "Exam-based knowledge certificate",
    "course_certificate": "Course certificate",
    "digital_badge": "Digital badge",
    "applied_skills": "Applied skills",
}
GROUPS = {
    "always_free": "FREE issued credentials",
    "conditional": "Conditional routes and fee-waiver opportunities",
    "paid": "Paid credentials",
    "unverified": "Unverified public prices",
    "azure_deferred": "Approximate budgets",
}
STATUSES = {"active", "beta", "retiring", "retired", "unverified"}


def amount(value):
    if isinstance(value, bool):
        raise ValueError("A boolean is not a monetary amount")
    try:
        result = Decimal(str(value))
    except InvalidOperation as exc:
        raise ValueError(f"Invalid monetary amount: {value!r}") from exc
    if not result.is_finite() or result < 0:
        raise ValueError(f"Amount must be finite and nonnegative: {value!r}")
    return result


def inr_estimate(value, currency, rates):
    currency = currency.upper()
    if currency not in rates:
        raise ValueError(f"No sourced exchange rate for {currency}")
    result = amount(value) * amount(rates["INR"]) / amount(rates[currency])
    return result.quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def cell(value):
    return re.sub(r"\s+", " ", str(value)).strip().replace("|", "&#124;")


def official_url(value, label):
    parsed = urlsplit(value or "")
    if parsed.scheme != "https" or not parsed.netloc or parsed.username or parsed.password:
        raise ValueError(f"{label} needs a credential-free HTTPS source URL")


def validate_budget_estimate(entry, rates):
    estimate = entry.get("budget_estimate")
    if estimate is None:
        return
    identifier = entry["id"]
    if entry["free_status"] not in {"azure_deferred", "unverified"}:
        raise ValueError(f"{identifier}: budget estimate cannot replace a verified fee")
    if (entry.get("price") or {}).get("amount") is not None:
        raise ValueError(f"{identifier}: budget estimate requires an unverified official fee")
    if not isinstance(estimate, dict):
        raise ValueError(f"{identifier}: budget estimate must be an object")
    for field in ("basis", "rationale", "estimated_on"):
        if not isinstance(estimate.get(field), str) or not estimate[field].strip():
            raise ValueError(f"{identifier}: budget estimate needs {field}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", estimate["estimated_on"]):
        raise ValueError(f"{identifier}: budget estimate needs a dated assumption")
    sources = estimate.get("source_urls")
    if not isinstance(sources, list) or not sources:
        raise ValueError(f"{identifier}: budget estimate needs evidence sources")
    for source in sources:
        official_url(source, f"{identifier} budget evidence")
    currency = estimate.get("currency")
    if not isinstance(currency, str):
        raise ValueError(f"{identifier}: budget estimate needs currency")
    for bounds in (estimate, *([estimate["starting_total"]] if "starting_total" in estimate else [])):
        if not isinstance(bounds, dict) or not bounds.get("basis"):
            raise ValueError(f"{identifier}: budget range needs a basis")
        lower, upper = amount(bounds.get("minimum")), amount(bounds.get("maximum"))
        if lower > upper:
            raise ValueError(f"{identifier}: budget range minimum exceeds maximum")
        inr_estimate(lower, currency, rates)
        inr_estimate(upper, currency, rates)
        if bounds is not estimate and (lower < amount(estimate["minimum"])
                                      or upper < amount(estimate["maximum"])):
            raise ValueError(f"{identifier}: starting total cannot undercut its exam range")


def budget_range(estimate, rates, bounds=None):
    bounds = estimate if bounds is None else bounds
    lower = inr_estimate(bounds["minimum"], estimate["currency"], rates)
    upper = inr_estimate(bounds["maximum"], estimate["currency"], rates)
    return f"~INR {lower:,.0f}-{upper:,.0f}"


def validate_entry(entry, root, rates):
    identifier = entry["id"]
    if entry["credential_kind"] not in KINDS:
        raise ValueError(f"{identifier}: unknown credential kind")
    if entry["free_status"] not in GROUPS or entry["status"] not in STATUSES:
        raise ValueError(f"{identifier}: unknown financial class or status")
    official_url(entry["official_url"], identifier)
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", entry["verified_on"]):
        raise ValueError(f"{identifier}: missing verification date")
    for field in ("name", "provider", "architect_role", "additional_costs",
                  "waiver_summary", "renewal_summary", "prerequisites_summary"):
        if not isinstance(entry.get(field), str) or not entry[field].strip():
            raise ValueError(f"{identifier}: missing {field}")
    relative = Path(entry["roadmap"])
    target = (root / relative).resolve()
    if (relative.is_absolute() or not target.is_relative_to((root / "certz").resolve())):
        raise ValueError(f"{identifier}: roadmap must stay inside certz")
    if target.name != "README.md":
        raise ValueError(f"{identifier}: roadmap must identify its credential README")
    for filename in ("README.md", "ROADMAP.md", "SOURCES.md"):
        if not target.with_name(filename).is_file():
            raise ValueError(f"{identifier}: missing {filename}")
    price = entry.get("price")
    value = price.get("amount") if isinstance(price, dict) else None
    category = entry["free_status"]
    validate_budget_estimate(entry, rates)
    if category == "azure_deferred":
        if value is not None:
            raise ValueError(f"{identifier}: deferred Azure price must not be numeric")
        return
    if value is None:
        if category not in ("unverified", "conditional"):
            raise ValueError(f"{identifier}: verified price required for {category}")
        return
    numeric = amount(value)
    if category == "always_free" and numeric != 0:
        raise ValueError(f"{identifier}: always-free credential has a nonzero fee")
    if category == "paid" and numeric == 0:
        raise ValueError(f"{identifier}: paid credential cannot have a zero fee")
    official_url(price.get("source_url"), f"{identifier} price")
    if not price.get("basis") or not price.get("verified_on"):
        raise ValueError(f"{identifier}: fee basis/date missing")
    inr_estimate(numeric, price["currency"], rates)


def load_entries(root, rates):
    entries = []
    seen = set()
    release = json.loads(
        (root / "site" / "data" / "catalogue-release.json").read_text(encoding="utf-8-sig")
    )
    released = release["manifests"]
    if len(released) != len(set(released)):
        raise ValueError("Duplicate provider manifest in the release list")
    deferrals = release.get("deferred_credentials", [])
    if not isinstance(deferrals, list):
        raise ValueError("deferred_credentials must be a list of IDs and reasons")
    deferred_ids = set()
    for deferral in deferrals:
        if (not isinstance(deferral, dict)
                or not isinstance(deferral.get("id"), str)
                or not deferral["id"].strip()
                or not isinstance(deferral.get("reason"), str)
                or not deferral["reason"].strip()):
            raise ValueError("Each credential deferral needs a nonempty ID and reason")
        if deferral["id"] in deferred_ids:
            raise ValueError(f"Duplicate deferred credential ID: {deferral['id']}")
        deferred_ids.add(deferral["id"])
    for relative in released:
        selected = Path(relative)
        manifest = (root / selected).resolve()
        if (selected.is_absolute() or len(selected.parts) != 3
                or selected.parts[0] != "certz" or selected.parts[1].startswith(".")
                or selected.name != "catalogue.json"
                or not manifest.is_relative_to(root.resolve())):
            raise ValueError(f"Invalid released manifest path: {relative}")
        data = json.loads(manifest.read_text(encoding="utf-8-sig"))
        for entry in data["credentials"]:
            validate_entry(entry, root, rates)
            if entry["id"] in seen:
                raise ValueError(f"Duplicate credential ID: {entry['id']}")
            seen.add(entry["id"])
            if entry["id"] not in deferred_ids:
                entries.append(entry)
    unknown = deferred_ids - seen
    if unknown:
        raise ValueError(f"Unknown deferred credential IDs: {', '.join(sorted(unknown))}")
    if not entries:
        raise ValueError("No reviewed provider entries released in data/catalogue-release.json")
    return entries


def fee_cells(entry, rates):
    category = entry["free_status"]
    price = entry.get("price") or {}
    value = price.get("amount")
    if entry.get("budget_estimate") and value is None:
        return "Budget estimate", budget_range(entry["budget_estimate"], rates)
    if category == "azure_deferred":
        return "Deferred", "Deferred"
    if value is None:
        return "Public fee unverified", "Not estimated"
    numeric = amount(value)
    original = f"{price['currency'].upper()} {numeric:,.2f}"
    converted = inr_estimate(numeric, price["currency"], rates)
    estimate = f"INR {converted:,.0f}"
    if price["currency"].upper() != "INR" and numeric:
        estimate = "~" + estimate
    return original, estimate


def render(entries, fx, base_path="."):
    rates = fx["units_per_eur"]
    out = [
        f"Catalogue: **{len(entries)} credential entries**. Source dates and fee "
        "conditions are recorded in each roadmap; research coverage is not worldwide completeness.",
        "",
        f"INR estimates use the **{fx['observed_on']} ECB** reference snapshot. "
        "Fees are for the stated basis, not automatically total career-path costs; "
        "taxes, mandatory extras and maintenance require the linked details.",
        "",
    ]
    for category, title in GROUPS.items():
        group = [e for e in entries if e["free_status"] == category]
        if not group:
            continue
        out.extend([
            f"### {title}", "",
            "| Credential / type | Fee and basis | INR for listed fee | Free/waiver evidence and mandatory extras |",
            "|---|---|---|---|",
        ])
        for entry in sorted(group, key=lambda e: (e["provider"], e["name"])):
            original, converted = fee_cells(entry, rates)
            price = entry.get("price") or {}
            name = cell(entry["name"])
            link = posixpath.relpath(entry["roadmap"].replace("\\", "/"), base_path).replace(" ", "%20")
            label = f"[{name}]({link})"
            if category == "always_free":
                label = "**FREE** " + label
            kind = KINDS[entry["credential_kind"]]
            state = entry["status"]
            detail = cell(entry["waiver_summary"])
            if entry.get("waiver_url"):
                official_url(entry["waiver_url"], f"{entry['id']} waiver")
                detail += f" [Source]({entry['waiver_url']})"
            detail += " Additional costs: " + cell(entry["additional_costs"])
            detail += " Renewal: " + cell(entry["renewal_summary"])
            detail += " Prerequisites: " + cell(entry["prerequisites_summary"])
            budget = entry.get("budget_estimate")
            basis = budget["basis"] if budget else price.get("basis") or (
                "Azure cost research deferred"
                if category == "azure_deferred"
                else "Fee basis not verified"
            )
            if budget:
                basis += f" Estimate dated {budget['estimated_on']}; not an official price."
                if budget.get("starting_total"):
                    basis += (" Starting without the required credential: "
                              + budget_range(budget, rates, budget["starting_total"])
                              + "; " + budget["starting_total"]["basis"])
            out.append(
                f"| {label}<br>{cell(entry['provider'])}; {kind}; {state} | {original}; "
                f"{cell(basis)} | "
                f"{converted} | {detail} |"
            )
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Fail if README differs")
    args = parser.parse_args()
    fx = json.loads((ROOT / "site" / "data" / "fx-reference.json").read_text(encoding="utf-8"))
    entries = load_entries(ROOT, fx["units_per_eur"])
    readme = ROOT / "certz" / "catalogue" / "README.md"
    original = readme.read_text(encoding="utf-8")
    if original.count(START) != 1 or original.count(END) != 1:
        raise ValueError("README needs exactly one ordered catalogue marker pair")
    before, remainder = original.split(START)
    if END not in remainder:
        raise ValueError("README catalogue markers are out of order")
    _, after = remainder.split(END)
    updated = before + START + "\n" + render(entries, fx, "certz/catalogue") + END + after
    if args.check:
        if original != updated:
            raise SystemExit("README catalogue is stale; run python site\\tools\\build_catalog.py")
    else:
        readme.write_text(updated, encoding="utf-8")
    print(f"Validated {len(entries)} credential entries")


if __name__ == "__main__":
    main()
