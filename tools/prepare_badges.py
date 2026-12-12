"""Prepare the offline artwork registry; never award or verify a credential.

Default operation is offline. --fetch-issuer explicitly retrieves only the eight
pinned CNCF assets below. Pillow is needed only for PNG inspection/sticker work.
"""

import argparse
from collections import defaultdict, deque
import hashlib
from html import escape
from io import BytesIO
import json
from pathlib import Path, PurePosixPath
import re
from urllib.parse import parse_qsl, urlsplit
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / "site" / "badges"
REGISTRY = ROOT / "data" / "badge-artwork.json"
PROVENANCE = ART / "provenance.json"
CNCF_REVISION = "2ccc6e6ad8d78c6c7bd10cd49dc64565c5d31995"
CNCF_ART = {
    "LinuxFoundation/CKA": "other/cka/color/kubernetes-cka-color.svg",
    "LinuxFoundation/CKAD": "other/ckad/color/kubernetes-ckad-color.svg",
    "LinuxFoundation/CKS": "other/kss/color/kubernetes-security-specialist-color.svg",
    "LinuxFoundation/KCNA": "other/kcna/color/kubernetes-kcna-color.svg",
    "LinuxFoundation/KCSA": "other/kcsa/color/kubernetes-kcsa-color.svg",
    "LinuxFoundation/KCA": "other/kca/color/kca-icon-color.svg",
    "LinuxFoundation/OTCA": "other/otca/color/otca-icon-color.svg",
    "LinuxFoundation/CNPE": "other/cnpe/color/cnpe-icon-color.svg",
}
KINDS = {"issuer-art", "user-supplied", "original-marker"}
MAX_ASSET_BYTES = 2 * 1024 * 1024

# These are descriptive pin-face aliases, not invented official exam codes.
MARKER_LABELS = {
    "AWS": {
        "AIPractitioner": "AI",
        "CloudOpsEngineerAssociate": "CLOUD|OPS",
        "CloudPractitioner": "CLOUD|BASE",
        "DataEngineerAssociate": "DATA|ENG",
        "DevOpsEngineerProfessional": "DEVOPS|PRO",
        "MachineLearningEngineerAssociate": "ML|ENG",
        "SecuritySpecialty": "SEC|SPEC",
        "SolutionsArchitectAssociate": "ARCH|ASSOC",
        "SolutionsArchitectProfessional": "ARCH|PRO",
    },
    "Anthropic": {
        "AIFluency": "AI|FLUENCY", "Claude101": "CLAUDE|101",
        "ClaudeCodeInAction": "CLAUDE|CODE", "MCPAdvanced": "MCP|ADV",
        "MCPIntroduction": "MCP|INTRO",
    },
    "Architecture": {
        "TOGAFFoundation": "TOGAF|FND", "TOGAFPractitioner": "TOGAF|PRAC",
    },
    "Cisco": {
        "IntroductionDataScience": "DATA|INTRO", "NetworkingBasics": "NET|BASE",
    },
    "CompTIA": {
        "CloudPlus": "CLOUD+", "LinuxPlus": "LINUX+", "SecurityPlus": "SEC+",
    },
    "Confluent": {"Administrator": "KAFKA|ADMIN", "Developer": "KAFKA|DEV"},
    "Databricks": {
        "Data-Engineer-Associate": "DATA|ASSOC",
        "Data-Engineer-Professional": "DATA|PRO",
        "Generative-AI-Engineer-Associate": "GEN AI|ASSOC",
        "Generative-AI-Fundamentals": "GEN AI|BASE",
        "Machine-Learning-Associate": "ML|ASSOC",
        "Machine-Learning-Professional": "ML|PRO",
    },
    "GitHub": {
        "Actions": "ACTIONS", "Administration": "ADMIN",
        "AdvancedSecurity": "SEC", "Copilot": "COPILOT", "Foundations": "FOUND",
    },
    "GoogleCareer": {
        "AdvancedDataAnalytics": "DATA|ADV", "BusinessIntelligence": "BIZ|INTEL",
        "Cybersecurity": "CYBER", "DataAnalytics": "DATA",
        "DigitalMarketingEcommerce": "MARKET", "ITAutomationPython": "PYTHON",
        "ITSupport": "IT|SUPPORT", "ProjectManagement": "PROJECT", "UXDesign": "UX",
    },
    "GoogleCloud": {
        "AssociateCloudEngineer": "CLOUD|ENG",
        "AssociateDataPractitioner": "DATA|PRAC",
        "AssociateGoogleWorkspaceAdministrator": "WORK|SPACE",
        "CloudDigitalLeader": "CLOUD|LEAD", "GenerativeAILeader": "GEN AI|LEAD",
        "ProfessionalAgenticArchitect": "AGENT|ARCH",
        "ProfessionalCloudArchitect": "CLOUD|ARCH",
        "ProfessionalCloudDatabaseEngineer": "CLOUD|DB",
        "ProfessionalCloudDevOpsEngineer": "DEVOPS",
        "ProfessionalCloudDeveloper": "CLOUD|DEV",
        "ProfessionalCloudNetworkEngineer": "CLOUD|NET",
        "ProfessionalCloudSecurityEngineer": "CLOUD|SEC",
        "ProfessionalDataEngineer": "DATA|ENG",
        "ProfessionalMachineLearningEngineer": "ML|ENG",
        "ProfessionalSecurityOperationsEngineer": "SEC|OPS",
    },
    "GoogleDevelopers": {"PlayStoreListing": "PLAY|LIST"},
    "GoogleEducation": {
        "CertifiedCoach": "COACH", "CertifiedGEGLeader": "GEG|LEAD",
        "CertifiedInnovator": "INNOV", "CertifiedTrainer": "TRAINER",
        "EducatorLevel1": "EDU|1", "EducatorLevel2": "EDU|2",
        "GeminiEducator": "GEMINI|EDU", "GeminiFaculty": "GEMINI|FACULTY",
        "GeminiStudentK12": "GEMINI|K12",
        "GeminiUniversityStudent": "GEMINI|UNI",
        "TrainerSkillsAssessment": "TRAINER|SKILLS",
    },
    "GoogleSkills": {
        "AIEssentials": "AI|BASE", "AIHealthcare": "AI|HEALTH",
        "AIProfessional": "AI|PRO", "CloudComputingFoundations": "CLOUD|BASE",
        "CloudCybersecurity": "CLOUD|CYBER", "CloudDataAnalytics": "CLOUD|DATA",
        "CloudEngineering": "CLOUD|ENG", "JobSearchWithAI": "AI|JOBS",
        "PromptingEssentials": "PROMPT",
    },
    "GoogleSkillshop": {
        "AIPerformanceAds": "AI ADS", "AdsApps": "APP ADS",
        "AdsCreative": "AD|CREATE", "AdsDisplay": "DISPLAY",
        "AdsMeasurement": "MEASURE", "AdsSearch": "SEARCH", "AdsVideo": "VIDEO",
        "AdvancedOmnichannel": "OMNI", "CampaignManager360": "CM|360",
        "ConversionOptimization": "CONVERT", "DisplayVideo360": "DV|360",
        "GoogleAnalytics": "ANALYT", "OfflineSales": "OFFLINE",
        "SearchAds360": "SA|360", "ShoppingAds": "SHOP",
    },
    "HashiCorp": {"TerraformAssociate": "TERRA|004", "VaultAssociate": "VAULT|003"},
    "HuggingFace": {
        "AgentsCompletion": "AGENTS|COURSE", "AgentsFundamentals": "AGENTS|BASE",
        "MCPCompletion": "MCP|COURSE", "MCPFundamentals": "MCP|BASE",
    },
    "IBM": {"AIFundamentals": "AI", "CybersecurityFundamentals": "CYBER",
            "DataFundamentals": "DATA"},
    "ISACA": {"AAISM": "AAISM"},
    "NVIDIA": {
        "Agentic-AI-Professional": "NCP-AAI", "NCA-AIIO": "NCA|AIIO",
        "NCA-GENL": "NCA|GENL", "NCP-GENL": "NCP|GENL",
    },
    "Neo4j": {"CertifiedProfessional": "GRAPH|PRO", "GenerativeAI": "GEN AI",
              "GraphDataScience": "GRAPH|DATA"},
    "OpenAI": {"AIFoundations": "AI|BASE", "APIPathway": "API|PATH"},
    "Oracle": {
        "OCI-AI-Foundations": "AI|BASE", "OCI-Architect-Associate": "ARCH|ASSOC",
        "OCI-Architect-Professional": "ARCH|PRO",
        "OCI-Data-Science-Professional": "DATA|SCI",
        "OCI-Enterprise-AI-Professional": "AI|PRO", "OCI-Foundations": "OCI|BASE",
    },
    "RedHat": {
        "OpenShiftAI": "AI|DEV", "OpenShiftAdministration": "SHIFT|ADMIN",
        "RHCE": "RHCE", "RHCSA": "RHCSA",
    },
    "Redis": {"GetStarted": "REDIS|START"},
    "Security": {"AIGP": "AIGP", "CC": "CC", "CCSK": "CCSK", "CCSP": "CCSP",
                 "CISSP": "CISSP"},
    "Snowflake": {
        "SnowPro-Architect": "ARCH", "SnowPro-Core": "CORE",
        "SnowPro-Data-Engineer": "DATA|ENG", "SnowPro-Gen-AI": "GEN AI",
    },
}

# All contours, palettes and line motifs below are original, not issuer designs.
SHAPES = {
    "orbit": "M128 14C195 14 244 55 244 124S197 242 128 242 12 193 12 124 61 14 128 14Z",
    "kite": "M128 11Q135 11 141 17L236 94Q244 101 241 115L216 210Q213 223 200 227L78 242Q64 244 57 232L14 137Q9 125 17 114L115 18Q121 11 128 11Z",
    "petal": "M74 14Q105 9 128 24 152 9 182 14 229 22 230 70 247 97 231 127 247 158 231 184 228 232 181 235 151 247 127 231 98 246 72 234 24 232 22 184 9 154 25 128 9 98 23 72 24 25 74 14Z",
    "ticket": "M42 17H214Q237 17 237 40V98Q219 109 237 126V215Q237 239 214 239H42Q19 239 19 215V157Q37 144 19 128V40Q19 17 42 17Z",
    "lozenge": "M87 13H169Q181 13 189 24L238 93Q245 104 241 119L216 214Q213 226 198 231L147 244Q128 248 109 244L58 231Q44 226 40 214L15 119Q11 104 18 93L67 24Q75 13 87 13Z",
    "bracket": "M62 15H194V28H222V61H239V195H222V228H194V241H62V228H34V195H17V61H34V28H62Z",
    "step": "M63 14H194V29H224V59H241V194H225V225H194V242H62V226H30V195H14V62H31V30H63Z",
    "octagon": "M79 13H177L242 78V178L178 243H78L13 178V79Z",
    "arch": "M24 111C24 53 66 13 128 13S232 53 232 111V212Q232 240 203 240H53Q24 240 24 212Z",
    "keystone": "M47 16H209Q231 16 237 37L244 71 216 218Q213 237 193 240H63Q43 237 40 218L12 71 19 37Q25 16 47 16Z",
    "ceramic": "M66 15Q91 7 110 16H193Q223 16 235 45L241 186Q244 221 213 236L75 244Q34 244 21 213L13 72Q12 30 45 21Z",
    "sunflower": "M128 13Q152 3 169 24 196 17 207 42 234 48 231 77 251 94 236 120 249 146 230 166 232 195 207 207 196 234 169 229 149 250 127 236 103 249 85 229 56 234 45 208 20 195 24 166 5 145 20 120 7 95 25 76 22 48 49 41 61 17 87 24 103 3 128 13Z",
    "capsule": "M71 13H177Q235 13 240 75L235 179Q232 240 171 242H79Q18 242 15 181L18 76Q21 13 71 13Z",
    "triangle": "M109 22Q128 7 147 22L232 177Q257 228 205 240H51Q0 228 24 177Z",
    "pentagon": "M74 14H184L239 88 219 215Q217 230 200 234L88 244Q71 245 61 234L14 166 24 61Z",
    "notch": "M58 14H198L218 45 241 62V196L215 215 198 242H58L40 215 15 196V62L40 45Z",
    "pebble": "M128 12C185 7 236 42 242 109S220 226 157 241 32 220 16 164 30 36 83 21Q105 12 128 12Z",
    "teardrop": "M111 15Q128 7 145 15C198 39 240 70 241 125S197 235 137 243 20 211 15 155 59 41 111 15Z",
    "frost": "M78 14H178L220 38 242 79V177L220 218 178 242H78L37 219 14 177V79L37 38Z",
    "opal": "M71 14H185Q210 14 221 37L242 89V168L221 218Q210 242 185 242H71Q46 242 35 218L14 168V89L35 37Q46 14 71 14Z",
    "bow": "M54 15Q128 4 202 15L238 54Q225 128 238 202L202 239Q128 250 54 239L18 202Q31 128 18 54Z",
    "trapezoid": "M55 14H201L239 49 226 210Q224 237 195 241H61Q32 237 30 210L17 49Z",
}


def finish(shape, enamel, metal, accent, ink="#fff4dd"):
    return {"shape": shape, "enamel": enamel, "metal": metal,
            "accent": accent, "ink": ink}


FINISHES = {
    "AWS": finish("orbit", ("#123c48", "#09232d"), ("#f0c897", "#875b3c"), "#f3ad70"),
    "Azure": finish("kite", ("#167bab", "#083f7c"), ("#d5efff", "#547caa"), "#9ae8ff", "#f7fbff"),
    "Google": finish("petal", ("#e8f4eb", "#9dccba"), ("#f9e3bb", "#9c8363"), "#bc665a", "#163e40"),
    "GitHub": finish("ticket", ("#353151", "#171725"), ("#ded4ed", "#726483"), "#c4b8ff", "#f4edff"),
    "Oracle": finish("lozenge", ("#a52e59", "#561e39"), ("#edc586", "#8a603c"), "#ffb5a0"),
    "HashiCorp": finish("bracket", ("#3b5450", "#192e2a"), ("#dedfc4", "#7d8772"), "#c3db95", "#f2f8e4"),
    "IBM SkillsBuild": finish("step", ("#334f85", "#192c57"), ("#dae3ee", "#687b98"), "#ffbc88", "#eef5ff"),
    "NVIDIA": finish("octagon", ("#224a3c", "#0c2826"), ("#e1c686", "#85714c"), "#c1dba7"),
    "Databricks": finish("arch", ("#375896", "#23365d"), ("#edc6a0", "#8d6850"), "#ffbd91"),
    "Red Hat": finish("keystone", ("#8e3b50", "#4f213c"), ("#e8c39b", "#87654c"), "#e7b08c"),
    "Anthropic": finish("ceramic", ("#eac0a4", "#cb9378"), ("#f6e2b9", "#9c7955"), "#775146", "#35252a"),
    "Hugging Face": finish("sunflower", ("#f2d579", "#cdaa4e"), ("#fff1b9", "#a48947"), "#83652c", "#3a321d"),
    "OpenAI": finish("capsule", ("#e2eee3", "#9bbcaa"), ("#f5f0d7", "#809b85"), "#527562", "#1c3e36"),
    "Cisco": finish("triangle", ("#0a7483", "#044450"), ("#def5eb", "#5a9d9a"), "#a6ecda", "#effff8"),
    "CompTIA": finish("pentagon", ("#61405e", "#362139"), ("#edc49d", "#8c6750"), "#eeb78a"),
    "ISACA": finish("notch", ("#375c67", "#163841"), ("#dce4d9", "#778f86"), "#a5d9bb", "#eaf6eb"),
    "Neo4j": finish("pebble", ("#246a63", "#0f403e"), ("#daeee1", "#67968e"), "#a8e4cc", "#e8fff3"),
    "Redis": finish("teardrop", ("#77304d", "#3f243e"), ("#ecd0ba", "#94697b"), "#e1a9b5"),
    "Snowflake": finish("frost", ("#bbdce9", "#74a6c1"), ("#f4f6ed", "#668fa8"), "#3f718c", "#163e57"),
    "ISC2": finish("octagon", ("#dce5d2", "#9db6a4"), ("#f1f0dc", "#788e7b"), "#527b67", "#153e37"),
    "Cloud Security Alliance": finish("opal", ("#524f87", "#2c2d58"), ("#e1d9ee", "#7a7196"), "#becbf5", "#f7f2ff"),
    "IAPP": finish("capsule", ("#76586d", "#402b46"), ("#f2e0d1", "#a0808c"), "#e9c2c2", "#fff2e4"),
    "The Open Group": finish("bow", ("#2b536e", "#1a354c"), ("#e8cc8d", "#8f7547"), "#d7e8f0"),
    "Confluent": finish("trapezoid", ("#ad6d43", "#6f3a2b"), ("#efd4ab", "#98724e"), "#b7d4e4"),
}

MOTIFS = {
    "chip": '<rect x="14" y="6" width="36" height="32" rx="7"/><rect x="24" y="15" width="16" height="14" rx="3"/><path d="M22 1V6M32 1V6M42 1V6M22 38V43M32 38V43M42 38V43M8 13H14M8 23H14M8 33H14M50 13H56M50 23H56M50 33H56"/>',
    "cloud": '<path d="M15 37C1 37 2 17 16 17 17 1 43-2 48 16 64 13 69 37 51 37Z"/><path d="M24 28H40"/>',
    "code": '<path d="M20 9 7 22 20 35M44 9 57 22 44 35M36 5 28 39"/>',
    "data": '<ellipse cx="32" cy="10" rx="22" ry="7"/><path d="M10 10V34C10 44 54 44 54 34V10M10 22C10 32 54 32 54 22"/>',
    "lock": '<rect x="14" y="18" width="36" height="25" rx="6"/><path d="M22 18V11C22-2 42-2 42 11V18M32 29V34"/>',
    "graph": '<path d="M15 29 29 11M35 10 51 20M51 26 39 37M18 33 32 38"/><circle cx="11" cy="33" r="5"/><circle cx="32" cy="7" r="5"/><circle cx="55" cy="23" r="5"/><circle cx="36" cy="40" r="5"/>',
    "compass": '<circle cx="32" cy="22" r="19"/><path d="M41 10 37 28 23 34 27 16ZM32 0V3M32 41V44M10 22H13M51 22H54"/>',
    "case": '<rect x="7" y="12" width="50" height="30" rx="7"/><path d="M23 12V6H41V12M7 25Q32 36 57 25M32 26V33"/>',
    "link": '<path d="M25 29 18 36C7 47-5 30 7 21L18 10C29-1 44 11 35 22M39 15 46 8C57-3 69 14 57 23L46 34C35 45 20 33 29 22M23 27 41 17"/>',
}


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def inventory(root=ROOT):
    release = json.loads((root / "data" / "catalogue-release.json").read_text("utf-8"))
    excluded = {e["id"] for e in release["deferred_credentials"]}
    grouped = defaultdict(list)
    seen = set()
    for manifest in release["manifests"]:
        data = json.loads((root / manifest).read_text("utf-8"))
        for entry in data["credentials"]:
            relative = PurePosixPath(entry["roadmap"])
            if (relative.is_absolute() or ".." in relative.parts
                    or "\\" in str(relative) or relative.name != "README.md"):
                raise ValueError(f"Unsafe credential roadmap: {relative}")
            if entry["id"] in seen:
                raise ValueError(f"Duplicate credential ID: {entry['id']}")
            seen.add(entry["id"])
            grouped[str(relative.parent)].append(entry)
    if not excluded <= seen:
        raise ValueError("A deferred credential is missing from release manifests")
    return dict(sorted(grouped.items())), excluded


def filename(directory, suffix):
    return re.sub(r"[^a-z0-9]+", "-", directory.lower()).strip("-") + suffix


def validate_svg(data):
    if len(data) > MAX_ASSET_BYTES:
        raise ValueError("Oversized SVG")
    lowered = data.lower()
    if b"<!doctype" in lowered or b"<!entity" in lowered:
        raise ValueError("SVG entities/DTD are not allowed")
    tree = ET.fromstring(data)
    if tree.tag != "{http://www.w3.org/2000/svg}svg":
        raise ValueError("Not an SVG document")
    forbidden = {"script", "foreignobject", "image", "iframe", "audio", "video",
                 "animate", "animatetransform", "set"}
    for node in tree.iter():
        if node.tag.rsplit("}", 1)[-1].lower() in forbidden:
            raise ValueError("SVG contains active or embedded content")
        for key, value in node.attrib.items():
            local = key.rsplit("}", 1)[-1].lower()
            if local.startswith("on"):
                raise ValueError("SVG event handler")
            if local in {"href", "src"} and not value.startswith("#"):
                raise ValueError("SVG external reference")
    # Local paint servers such as url(#gradient) are safe; network/font CSS is not.
    content = data.decode("utf-8")
    if re.search(r"@import|@font-face|(?:https?:)?//(?!www\.w3\.org)", content, re.I):
        raise ValueError("SVG remote content")
    for reference in re.findall(r"url\((.*?)\)", content, re.I):
        if not reference.strip(" '\"").startswith("#"):
            raise ValueError("SVG external paint reference")
    return tree


def marker_design(directory, entries):
    family, leaf = directory.split("/", 1)
    exams = list(dict.fromkeys(str(e["exam"]) for e in entries if e.get("exam")))
    try:
        lines = exams or MARKER_LABELS[family][leaf].split("|")
    except KeyError:
        raise ValueError(f"No reviewed short study label: {directory}") from None
    if not 1 <= len(lines) <= 2 or any(
            not re.fullmatch(r"[A-Z0-9+ -]{1,7}", line) for line in lines):
        raise ValueError(f"Pin face needs one/two short reviewed labels: {directory}")
    provider = ("Azure" if family == "Azure" else
                "Google" if family.startswith("Google") else entries[-1]["provider"])
    profile = dict(FINISHES[provider])
    if provider == "Google":
        profile["accent"] = {
            "GoogleCareer": "#aa664f", "GoogleCloud": "#437d85",
            "GoogleDevelopers": "#825e8a", "GoogleEducation": "#b17c42",
            "GoogleSkills": "#587c4b", "GoogleSkillshop": "#a25568",
        }[family]
    words = " ".join(entry["name"] for entry in entries).lower()
    if "mcp" in words or "model context" in words:
        motif = "link"
    elif any(word in words for word in ("security", "cyber", "vault", "aigp", "aaism")):
        motif = "lock"
    elif any(word in words for word in ("code", "developer", "python", "api ")):
        motif = "code"
    elif any(word in words for word in ("artificial", " ai", "machine learning", "agents", "gemini", "prompt")):
        motif = "chip"
    elif "graph" in words or "network" in words:
        motif = "graph"
    elif "data" in words or "analytics" in words or "redis" in words:
        motif = "data"
    elif "cloud" in words:
        motif = "cloud"
    elif any(word in words for word in ("marketing", "ads", "project", "business", "career")):
        motif = "case"
    else:
        motif = "compass"
    return {"lines": lines, "label_basis": "exam" if exams else "descriptive-alias",
            "provider": provider, "profile": profile, "motif": motif}


def make_marker(directory, entries, excluded):
    design = marker_design(directory, entries)
    lines, profile = design["lines"], design["profile"]
    shape = SHAPES[profile["shape"]]
    light, dark = profile["enamel"]
    metal_light, metal_dark = profile["metal"]
    ink, accent = profile["ink"], profile["accent"]
    research = any(entry["id"] in excluded for entry in entries)
    status = "RESEARCH" if research else "STUDY"
    title = "Original study emblem: " + " / ".join(
        dict.fromkeys(entry["name"] for entry in entries)
    )
    size = min(58 if len(lines) == 1 else 46,
               188 / (max(map(len, lines)) * .66))
    baselines = [169] if len(lines) == 1 else [148, 187]
    face_limit = (158 if profile["shape"] == "kite" and len(lines) > 1 else
                  166 if profile["shape"] in {"kite", "keystone"} else 178)
    status_y = {"kite": 63, "triangle": 75}.get(profile["shape"], 56)
    icon_transform = {
        "kite": "translate(102.4 70) scale(.8)",
        "triangle": "translate(108.8 82) scale(.6)",
    }.get(profile["shape"], "translate(96 61)")
    lettering = "".join(
        f'<text x="128" y="{y}" font-size="{size:.2f}" font-weight="900" '
        f'textLength="{min(face_limit, size * .62 * len(line)):.2f}" '
        'lengthAdjust="spacingAndGlyphs">'
        f"{escape(line)}</text>"
        for line, y in zip(lines, baselines)
    )
    inset = "translate(128 128) scale(.91) translate(-128 -128)"
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" '
        'viewBox="0 0 256 256" role="img" aria-labelledby="title description">\n'
        f'<title id="title">{escape(title)}</title>\n'
        '<desc id="description">Original geometric enamel study emblem, not issuer artwork. '
        'ORIGINAL MARKER · NOT AN ISSUED AWARD. No achievement or endorsement. '
        f'Face wording is {"catalogue exam code" if design["label_basis"] == "exam" else "a descriptive study alias, not an official exam code"}.'
        '</desc>\n'
        '<defs>'
        f'<linearGradient id="metal" x1="0" y1="0" x2="1" y2="1">'
        f'<stop stop-color="{metal_light}"/><stop offset=".48" stop-color="{metal_dark}"/>'
        f'<stop offset="1" stop-color="{metal_light}"/></linearGradient>'
        f'<linearGradient id="enamel" x1="0" y1="0" x2=".35" y2="1">'
        f'<stop stop-color="{light}"/><stop offset="1" stop-color="{dark}"/></linearGradient>'
        f'<clipPath id="face"><path d="{shape}" transform="{inset}"/></clipPath>'
        '</defs>\n'
        f'<path d="{shape}" fill="url(#metal)" stroke="#fffaf0" stroke-width="8" stroke-linejoin="round"/>\n'
        f'<path d="{shape}" transform="{inset}" fill="url(#enamel)" stroke="{metal_dark}" stroke-width="2"/>\n'
        '<g clip-path="url(#face)">'
        '<path d="M-5 69Q120-8 269 55V-5H-5Z" fill="#fff" opacity=".12"/>'
        f'<path d="M-9 216Q122 164 268 212" fill="none" stroke="{accent}" stroke-width="24" opacity=".09"/>'
        '<path d="M33 53Q22 113 37 168" fill="none" stroke="#fff" stroke-width="2" opacity=".23"/>'
        '</g>\n'
        f'<g transform="{icon_transform}" fill="none" stroke="{accent}" stroke-width="3.5" '
        f'stroke-linecap="round" stroke-linejoin="round">{MOTIFS[design["motif"]]}</g>\n'
        f'<g fill="{ink}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif">'
        f'<text x="128" y="{status_y}" font-size="17" font-weight="700" letter-spacing="2">{status}</text>'
        f'{lettering}'
        '<text x="128" y="210" font-size="17" font-weight="700" letter-spacing=".8">NOT ISSUED</text>'
        '</g>\n'
        '</svg>\n'
    ).encode("utf-8")


def sticker(image, threshold=240, cutline=4, padding=2):
    """Remove only edge-connected near-white; closed internal white stays white."""
    from PIL import Image, ImageFilter

    image = image.convert("RGBA")
    width, height = image.size
    if not width or not height or width * height > 16_000_000:
        raise ValueError("Invalid or oversized sticker input")
    pixels = image.load()
    visited = bytearray(width * height)
    queue = deque()

    def enqueue(x, y):
        index = y * width + x
        if visited[index]:
            return
        visited[index] = 1
        red, green, blue, alpha = pixels[x, y]
        if alpha <= 8 or (min(red, green, blue) >= threshold
                          and max(red, green, blue) - min(red, green, blue) <= 16):
            queue.append((x, y))

    for x in range(width):
        enqueue(x, 0)
        enqueue(x, height - 1)
    for y in range(height):
        enqueue(0, y)
        enqueue(width - 1, y)
    while queue:
        x, y = queue.popleft()
        pixels[x, y] = (255, 255, 255, 0)
        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < width and 0 <= ny < height:
                enqueue(nx, ny)
    box = image.getbbox()
    if box is None:
        raise ValueError("Sticker input contains no foreground")
    image = image.crop(box)
    margin = cutline + padding
    canvas = Image.new("RGBA", (image.width + 2 * margin, image.height + 2 * margin))
    canvas.paste(image, (margin, margin))
    mask = canvas.getchannel("A").point(lambda a: 255 if a else 0)
    outline = mask.filter(ImageFilter.MaxFilter(2 * cutline + 1))
    backing = Image.new("RGBA", canvas.size, "white")
    backing.putalpha(outline)
    return Image.alpha_composite(backing, canvas)


def fetch_issuer_assets():
    """Explicit, bounded maintenance fetch, never used by website/runtime/check."""
    ART.mkdir(parents=True, exist_ok=True)
    for directory, path in CNCF_ART.items():
        url = f"https://raw.githubusercontent.com/cncf/artwork/{CNCF_REVISION}/{path}"
        request = Request(url, headers={"User-Agent": "certzDesk-artwork-maintenance/1"})
        with urlopen(request, timeout=30) as response:
            if urlsplit(response.url).hostname != "raw.githubusercontent.com":
                raise ValueError("Unexpected artwork redirect")
            data = response.read(MAX_ASSET_BYTES + 1)
            if response.headers.get_content_type() not in {
                    "image/svg+xml", "text/plain", "application/octet-stream"}:
                raise ValueError("Unexpected artwork content type")
        validate_svg(data)
        (ART / filename(directory, "-issuer.svg")).write_bytes(data)


def expected_registry(grouped, excluded):
    reviewed = json.loads(PROVENANCE.read_text("utf-8"))
    overrides = reviewed.get("approved_badges", {})
    providers = reviewed.get("approved_providers", {})
    if not set(overrides) <= set(grouped) - set(CNCF_ART) - {"Azure/AZ900"}:
        raise ValueError("Reviewed overrides must target other released directories")
    badges = {}
    generated = {}
    for directory, entries in grouped.items():
        names = " / ".join(dict.fromkeys(e["name"] for e in entries))
        source = entries[-1]["official_url"]
        if directory == "Azure/AZ900":
            asset = "azure-az900-sticker.png"
            kind = "user-supplied"
            source = ""
            label = "User-supplied AZ-900 sticker (illustration; not an earned credential)"
        elif directory in CNCF_ART:
            asset = filename(directory, "-issuer.svg")
            kind = "issuer-art"
            label = f"Issuer programme artwork (illustration; not earned): {names}"
        elif directory in overrides:
            badges[directory] = dict(overrides[directory])
            continue
        else:
            asset = filename(directory, "-marker.svg")
            kind = "original-marker"
            label = f"Original enamel study emblem (not issuer artwork or an award): {names}"
            if any(e["id"] in excluded for e in entries):
                label += " [Excluded research; not admitted]"
            if len(entries) > 1:
                label += " [Shared historical/current directory]"
            generated[asset] = make_marker(directory, entries, excluded)
        badges[directory] = {
            "asset": f"site/badges/{asset}",
            "kind": kind,
            "source_url": source,
            "label": label,
        }
    registry = {"schema_version": 1, "badges": badges}
    if providers:
        registry["providers"] = providers
    return registry, generated


def validate_raster(data):
    from PIL import Image
    with Image.open(BytesIO(data)) as image:
        image.verify()
    with Image.open(BytesIO(data)) as image:
        if image.width * image.height > 16_000_000:
            raise ValueError("Oversized artwork dimensions")
        if image.convert("RGBA").getchannel("A").getextrema()[0] != 0:
            raise ValueError("Artwork must have transparency")


def refresh_original_provenance(registry, grouped, excluded, generated):
    """Refresh only locally generated art; never rebaseline downloaded artwork."""
    provenance = json.loads(PROVENANCE.read_text("utf-8"))
    for section in ("badges", "providers"):
        for entry in registry.get(section, {}).values():
            if entry["kind"] != "original-marker":
                actual = sha256((ROOT / entry["asset"]).read_bytes())
                if actual != provenance["assets"][entry["asset"]]["sha256"]:
                    raise ValueError("Verified/supplied art changed; refusing original refresh")
    for directory, entry in registry["badges"].items():
        if entry["kind"] != "original-marker":
            continue
        design = marker_design(directory, grouped[directory])
        content = generated[PurePosixPath(entry["asset"]).name]
        details = provenance["assets"][entry["asset"]]
        details.update({
            "sha256": sha256(content),
            "bytes": len(content),
            "owner": "Original certzDesk geometric enamel study emblem; credential names belong to their respective owners",
            "permission_basis": "Original contours, palettes, material effects and generic line motifs, not copied issuer logos, badge designs or award trade dress. Descriptive face aliases are not official exam-code assertions.",
            "transformation": "Generated locally by tools/prepare_badges.py; reviewed catalogue exam codes or curated descriptive aliases; not an issuer asset",
            "original_design": {
                "revision": "enamel-v1",
                "provider_profile": design["provider"],
                "shape": design["profile"]["shape"],
                "motif": design["motif"],
                "face_lines": design["lines"],
                "label_basis": design["label_basis"],
                "source_fields": ["exam"] if design["label_basis"] == "exam"
                                 else ["name", "roadmap"],
                "research": any(record["id"] in excluded for record in grouped[directory]),
            },
        })
    PROVENANCE.write_text(json_text(provenance), encoding="utf-8")


def validate_registry(registry, grouped, root=ROOT):
    if (set(registry) - {"schema_version", "badges", "providers"}
            or not {"schema_version", "badges"} <= set(registry)
            or registry["schema_version"] != 1):
        raise ValueError("Unexpected registry schema")
    if set(registry["badges"]) != set(grouped):
        raise ValueError("Artwork directory coverage differs from release inventory")
    assets = set()
    provider_names = {
        "Azure" if directory.startswith("Azure/") else
        "Google" if directory.startswith("Google") else entry["provider"]
        for directory, entries in grouped.items() for entry in entries
    }
    if not set(registry.get("providers", {})) <= provider_names:
        raise ValueError("Unknown provider identity key")
    entries = [
        (key, entry, KINDS) for key, entry in registry["badges"].items()
    ] + [
        (key, entry, {"provider-identity"})
        for key, entry in registry.get("providers", {}).items()
    ]
    for directory, entry, allowed_kinds in entries:
        if set(entry) != {"asset", "kind", "source_url", "label"}:
            raise ValueError(f"Unexpected badge interface: {directory}")
        if entry["kind"] not in allowed_kinds or not entry["label"]:
            raise ValueError(f"Invalid badge semantics: {directory}")
        asset = entry["asset"]
        if not re.fullmatch(r"site/badges/[a-z0-9-]+\.(?:svg|png|webp)", asset):
            raise ValueError(f"Unsafe/non-flat artwork path: {asset}")
        if asset in assets:
            raise ValueError(f"Duplicate artwork path: {asset}")
        assets.add(asset)
        if entry["kind"] == "user-supplied" and not entry["source_url"]:
            pass
        else:
            url = urlsplit(entry["source_url"])
            if (url.scheme != "https" or not url.hostname or url.username
                    or url.password or url.port not in (None, 443)
                    or any(key != "hl" for key, _ in parse_qsl(url.query))):
                raise ValueError("A public credential-free HTTPS source is required")
        path = root / asset
        data = path.read_bytes()
        if not data or len(data) > MAX_ASSET_BYTES:
            raise ValueError(f"Empty or oversized asset: {asset}")
        if path.suffix == ".svg":
            validate_svg(data)
        else:
            validate_raster(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify without writes/network")
    parser.add_argument("--fetch-issuer", action="store_true",
                        help="Fetch eight fixed-revision official CNCF SVG files")
    parser.add_argument("--az900-input", type=Path, help="Local user-supplied PNG; never uploaded")
    parser.add_argument("--refresh-originals", action="store_true",
                        help="After visual review, refresh generated-original hashes only")
    args = parser.parse_args()
    if args.check and (args.fetch_issuer or args.az900_input or args.refresh_originals):
        parser.error("--check cannot download or transform assets")
    if args.refresh_originals and (args.fetch_issuer or args.az900_input):
        parser.error("--refresh-originals cannot replace downloaded/supplied artwork")
    grouped, excluded = inventory()
    expected, generated = expected_registry(grouped, excluded)
    if args.check:
        actual = json.loads(REGISTRY.read_text("utf-8"))
        if actual != expected:
            raise ValueError("Registry is stale; run tools/prepare_badges.py")
        for name, data in generated.items():
            if (ART / name).read_bytes() != data:
                raise ValueError(f"Original marker is stale: {name}")
        validate_registry(actual, grouped)
        provenance = json.loads(PROVENANCE.read_text("utf-8"))
        registered_assets = {
            entry["asset"] for section in ("badges", "providers")
            for entry in actual.get(section, {}).values()
        }
        if set(provenance["assets"]) != registered_assets:
            raise ValueError("Provenance does not cover exactly the registered assets")
        for asset, details in provenance["assets"].items():
            if sha256((ROOT / asset).read_bytes()) != details["sha256"]:
                raise ValueError(f"Artwork provenance hash mismatch: {asset}")
        on_disk = {
            path.relative_to(ROOT).as_posix() for path in ART.iterdir()
            if path.suffix in {".svg", ".png", ".webp"}
        }
        if on_disk != registered_assets:
            raise ValueError("Orphaned or missing local artwork files")
    else:
        ART.mkdir(parents=True, exist_ok=True)
        if args.refresh_originals:
            refresh_original_provenance(expected, grouped, excluded, generated)
        if args.fetch_issuer:
            fetch_issuer_assets()
        if args.az900_input:
            from PIL import Image
            with Image.open(args.az900_input) as image:
                sticker(image).save(ART / "azure-az900-sticker.png", optimize=True)
        for name, data in generated.items():
            (ART / name).write_bytes(data)
        validate_registry(expected, grouped)
        REGISTRY.write_text(json_text(expected), encoding="utf-8")
    counts = {kind: sum(b["kind"] == kind for b in expected["badges"].values())
              for kind in sorted(KINDS)}
    print(json_text({"directories": len(grouped), "excluded_records": len(excluded),
                     "artwork": counts,
                     "provider_logos": len(expected.get("providers", {}))}).strip())


if __name__ == "__main__":
    main()
