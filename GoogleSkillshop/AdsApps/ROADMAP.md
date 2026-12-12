# Apps: acquire useful activity, not just installation counts

## 0. Prerequisite capsule

An **install** adds the application; **activation** is a specified useful first action; **retention** concerns continued use. These are different events. A **conversion value** is the business value attached to an accepted action, not necessarily revenue. An **SDK (software development kit)** is a library integrated into an app; it can send telemetry but needs correct configuration, permission and privacy handling. **Firebase** is Google's app-development platform, including measurement integrations. A third-party measurement link is an integration identifier, not a secret or permission to expose customer data.

Refresher: draw `ad interaction → install → activation → purchase`, marking which events the business actually values. No SDK installation or real app is required.

## 1. Official outcomes and module map

Current course 17287: explain discovery/engagement, create campaigns against goals, improve campaign/creative/measurement performance, and improve app quality/discoverability.

| Stage | Public subordinate titles |
|---|---|
| A: Ecosystem and goal | Understand the Apps Ecosystem; Explore Google App Campaigns; Define Your App Campaign Goal |
| B: Measurement and setup | Measure What Matters in App Campaigns; Begin with App Campaign Settings; Discover Guidance for Making Effective App Creative; One Minute Demo: Setting Third Party Link IDs (HTML (Page)); One Minute Demo: Importing Conversion Values (HTML (Page)); One Minute Demo: Firebase Integration (HTML (Page)) |
| C: Improve quality and scale responsibly | The Role of the Marketer in App Campaigns; Guide the Machine for a Better App Campaign; Understand Your App Campaign Results; Optimize the App Experience; Expand App Reach Across Markets |
| Assessment/preparation | Knowledge Check Assessment (optional); Disclaimer; Google Ads Apps Assessment |

Demo titles document listed modules; they do not mean this task executed an integration.

## 2. Worked case with supplied inputs

Fictional **Trail Notes** measures useful activation as completing an offline map download within seven days. The paper acquisition ceiling is **500 units**.

| Market | Cost | Installs | Activations within 7 days | Purchases |
|---|---:|---:|---:|---:|
| North | 200 | 200 | 40 | 8 |
| South | 300 | 600 | 30 | 9 |

**A output:** choose seven-day activation, not install count, as the primary optimization outcome. Define one activation per installation, a valid timestamp/window, test-device exclusion and authorized data use.

**B output:** cost/install = **1** North and **0.50** South. Cost/activation = **5** and **10**. Activation rates = **20%** and **5%**. Total activations **70**, overall cost/activation **7.14**. The cheap-install market is not the cheap-activation market. Validate event ingestion before changing a campaign goal; an SDK emitting an event is not proof the right event was counted.

**C annotated decision:** examine South's onboarding, download availability and creative expectation alignment before expanding. A market translation or store listing can change experience quality, not only reach. These counts do not prove which cause explains South's lower activation. Keep the 500 ceiling and use controlled paper hypotheses.

## 3. Changed-condition retry

**Evidence maturity change:** South's cohort is only two days old, while North has a full seven-day window. The seven-day business rule is unchanged. **Expected answer:** the 5% South rate is provisional and not comparable. At day seven South reaches **120 activations**: cost/activation **2.50**, rate **20%**. The mature efficiency ranking reverses. Compare equally aged cohorts and record conversion lag rather than changing the goal after seeing early data.

## 4. Cumulative questions and explained answers

1. Does nine purchases prove South meets the activation goal? **No. Purchases and activation are different contracted events; event relationships need definition, not assumption.**
2. Why not trust install CPA alone? **It rewards acquisition without proving useful app engagement.**
3. What did the retry change? **Observation maturity, not eligibility or the seven-day activation definition.**
4. Can a measurement SDK override denied permissions? **No. Integration convenience does not grant lawful collection or audience activation.**

## 5. Revision and handoff

**Day 1:** derive install/activation costs. **Day 7:** rebuild the maturity retry and draw the event contract. **Day 30:** define a retention objective and explicitly label that as a different business goal requiring a new observation window.

Readiness evidence: accurate event dictionary, cohort-age comparison, creative/experience hypotheses and every module's purpose. Optional next: [Analytics](../GoogleAnalytics/README.md) for event scope and [Measurement](../AdsMeasurement/README.md) for integration/causality boundaries. No hands-on integration or learner certification is established.
