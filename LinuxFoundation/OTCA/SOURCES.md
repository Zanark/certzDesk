# OTCA sources and findings

**Research cutoff: 2026-12-12.** Full listed pages and all three pages of the official PDF were read;
search snippets were not used as final evidence.

| ID | Official source | Evidence / reading boundary |
|---|---|---|
| O1 | [LF OTCA product](https://training.linuxfoundation.org/certification/opentelemetry-certified-associate-otca/) | Exact credential, USD250 exam-only/USD495 optional bundle, 90 minutes, two-year validity, twelve-month eligibility, one retake, no prerequisites, all20 bullets. Metadata still says “Coming Soon,” but the visible page says Now Available and provides exam enrolment; corroborated by O2. No checkout was executed. |
| O2 | [CNCF OTCA](https://www.cncf.io/training/certification/otca/) | Active exam description, USD250 including free retake, four weights18/46/26/10, audiences and curriculum link. Its isolated “OCTA” typo does not change the credential ID. |
| O3 | [Official OTCA curriculum, 3-page PDF](https://raw.githubusercontent.com/cncf/curriculum/main/OTCA_Curriculum.pdf) | Physical p2 contains all four domains and20 bullets; total weights100%. PDF fully read including cover and publisher page. Repository main is mutable: recheck for a future sitting. |
| O4 | [LF multiple-choice FAQ](https://docs.linuxfoundation.org/tc-docs/certification/faq-mc) | Ninety-minute MC format, published75% pass threshold, two-year validity, renewal by exam before expiry; CARE list does not name OTCA. Proctoring/privacy/system requirements are separate from local study. |
| O5 | [LiFT scholarships](https://training.linuxfoundation.org/about/scholarships/) | Competitive no-cost training/certification awards;2027 applications open April. No specific learner/OTCA award verified. |
| O6 | [OpenTelemetry observability primer](https://opentelemetry.io/docs/concepts/observability-primer/) | Full primer: signals, user-centred reliability, logs/spans/traces, attributes, SLIs/SLOs. |
| O7 | [Collector configuration](https://opentelemetry.io/docs/collector/configuration/) | Entire page read across both portions: component definitions versus service enablement, ordered processors, connectors/extensions, TLS/auth, environment/config composition. Version-specific example executability was not tested. |
| O8 | [Instrumentation scope](https://opentelemetry.io/docs/concepts/instrumentation-scope/) | Full page read for novice repair: scope identifies emitting software/module/library, with name and optional version/schema/attributes; chosen through provider tracer/meter/logger acquisition, not an authorization scope. |
| O9 | [Metrics concepts](https://opentelemetry.io/docs/concepts/signals/metrics/) | Full page read: instruments, histogram aggregation, provider/meter/exporter, views and cardinality. Roadmap bucket bounds/counts are original examples, not defaults or an executed SDK. |
| O10 | [Sampling concepts](https://opentelemetry.io/docs/concepts/sampling/) | Full page read: sampled/not-sampled, head/tail distinctions and operational trade-offs; the roadmap supplies decisions rather than claiming a probabilistic implementation or every-error retention. |
| O11 | [Tracing SDK specification](https://opentelemetry.io/docs/specs/otel/trace/sdk/) | Full page read across all three portions: provider shutdown/force-flush, sampler decisions, bounded batch queues and processor/exporter lifecycle. Only stable lifecycle concepts used; development-labelled sampler/tracer features are not presented as implemented exam requirements. |

## Interpretation and unknowns

The roadmap maps every O3 bullet individually. Repeated names such as Context Propagation are counted
in each domain because the issuer lists them separately: total20 is a blueprint-bullet count, not20
unique concepts. Domain1=4; domain2=7; domain3=5; domain4=4.

All rows, queue rates and answers are original teaching fixtures. They are not actual production
measurements, leaked exam questions or executed labs. O6/O7 ground conceptual explanations;
other linked technical resources inside those pages were not individually read.

Unverified: India checkout/taxes, future exam/renewal price, scholarship coverage, actual exam booking,
individual readiness, and exact-credential labour-market frequency. No live paid resources or
proctoring software were installed. A free retake inside a purchased exam is not free certification.
