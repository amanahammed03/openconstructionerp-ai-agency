# Daily Market Brief: OpenConstructionERP, competitors and buyers

**Date:** 2026-12-02
**Author:** GTM Engineer (academic AI marketing agency, course project; not affiliated with OpenConstructionERP or DataDrivenConstruction)
**Status:** Draft for internal review. Nothing here has been published or sent.

---

## 1. Today's headline

OpenConstructionERP pitches itself as "The open-source construction ERP. BOQ, BIM and CAD takeoff, 4D scheduling, 5D cost and tendering in one self-hosted platform" [1]. Its strongest GTM angle is price. The README says it is "Free forever" with "No subscriptions, no per-seat fees, no vendor lock-in" [1]. The incumbent tools buyers already pay for charge per seat (Bluebeam [5]) or by construction volume (Procore [7]). The biggest risk to that angle is trust. Directory review pages show almost no user reviews yet [3], and its desktop builds are reported as unsigned, which triggers OS warnings [1].

## 2. Product snapshot (verified from public sources)

| Item | Finding | Source |
|---|---|---|
| License | AGPL-3.0; a commercial license is also mentioned | [1], [4] |
| Deployment | Self-hosted: desktop app (Win, macOS Apple Silicon, Linux), `pip install openconstructionerp`, Docker, source | [1] |
| Core scope | IFC/Revit/DWG/PDF takeoff, BOQ editor with GAEB XML/Excel/PDF export, 4D Gantt, validation against DIN 276, NRM, MasterFormat | [1] |
| AI | "Connect any LLM provider (Anthropic, OpenAI, Gemini, Mistral, Groq, DeepSeek)" | [1] |
| Localisation | README says 45 UI languages, the About box says 44; "30+" regional standards; "9 cost bases covering 40+ markets" | [1] |
| GitHub traction | About 1.5k stars, 463 forks, 10,187 commits (read from the repo page on 2026-12-02) | [1] |
| Downloads claim | 197,000+ total claimed in the README (not independently verified) | [1] |
| Latest release / date | Not confirmed. Sources conflict (20.4.0 in the README summary; 14.4.0 in a docs index; older PyPI pages 6.x) | [1], [2], [4] |
| Third-party reviews | Capterra listing shows 0 user ratings; G2 review count not found | [3], [10] |

**Data quality note:** public figures disagree with each other. Examples: 44 vs 45 languages, "55,000+" vs "120,000" cost items, several version numbers. Any marketing copy should use figures taken from the repo itself on the day it is written.

## 3. Competitor landscape

The README compares itself only to unnamed categories ("Enterprise BIM", "CAD Takeoff", "Legacy Estimating", "PDF Markup"), with indicative prices of ~€500, ~€300, ~€200 and ~€30 per seat per month, and says it "is not affiliated with any commercial vendor in the categories above" [1]. The named mapping below is the agency's own analysis, built from each vendor's public pages.

| Competitor | Model and price (public) | Overlap with OCERP | Where OCERP can win | Where OCERP is weaker |
|---|---|---|---|---|
| **Procore** (construction management) | Annual fee by product, based on Annual Construction Volume, with unlimited users. No public rate card; quote only [7]. Third-party estimates vary widely and are unverified [8] | Scheduling, documents, field/daily logs, finance | No volume-based fee; self-hosting and data ownership | Market presence, ecosystem, support. OCERP's field depth vs Procore was not verified |
| **Bluebeam Revu** (PDF markup and takeoff) | Per user, billed annually. Official page shows $260 / $300 / $400 tiers; third parties list $330 / $440 for the upper tiers, so it is unconfirmed [5], [6] | PDF/DWG takeoff and quantities | Takeoff that feeds a BOQ and cost database in one tool, at no seat cost | Bluebeam is the PDF workflow most estimators already use daily |
| **OpenProject BIM** (open source PM) | Open source. BCF module noted as an Enterprise add-on; a 6.95/member/month figure is unconfirmed [9] | IFC viewer (xeokit), BCF 2.1 issues, Revit add-in [9] | Estimating, BOQ, cost data and tendering, which OpenProject's BIM pages do not cover [9] | OpenProject has a longer track record as a PM tool |
| **Odoo / general ERP** | Appears in open-source Procore-alternative lists [11] | Generic ERP and finance | Construction-native: BOQ, GAEB, DIN 276, IFC | Odoo's broader ERP ecosystem; construction fit needs custom modules (agency inference) |
| **Legacy estimating suites** (e.g. RIB iTWO, CostX, Autodesk) | Not researched today; prices not found | 5D estimating | Not assessed | Not assessed |

## 4. Buyer research

**Likely buyers (inferred from the product's own feature set):** cost estimators and quantity surveyors at small and mid-size contractors and consultancies, especially in DIN 276/GAEB markets (DACH) and markets with bundled national cost bases (Brazil SINAPI, Spain, Italy, Turkey, Vietnam, Indonesia) [1]. The README does not name a target buyer explicitly (not found).

**What blocks adoption, per public research:**
- RICS research identifies "cost and effort required, cultural resistance to change and low return on investment" as barriers. The cost, effort and change burden was the top blocker for 53% of respondents in one RICS survey [12].
- RICS's digitalisation report found adoption "essentially unchanged" despite expected growth [13].
- A 2025 academic paper on QS software implementation points to deficiencies and inefficiencies in rollout, especially in developing countries [14].

**Implication:** a free license removes the purchase price but not the "effort and change" cost, which RICS ranks first. Messaging should lead with migration effort ("import your existing Excel / GAEB BOQ in minutes") and proof of output quality, not only with "free".

## 5. Positioning hypotheses to test (drafts)

1. **"Your estimate, your server."** For firms wary of per-seat or volume pricing and cloud lock-in. Proof points: AGPL, self-hosted, no seat fees [1].
2. **"From model to priced BOQ in one tool."** Replaces a Bluebeam-plus-Excel chain. Proof points: takeoff linked to source elements, cost bases, GAEB export [1].
3. **"Local standards out of the box."** For DACH and emerging-market estimators. Proof points: DIN 276, NRM, MasterFormat, SINAPI, national cost bases [1].

## 6. Risks and gaps to watch

- **Social proof gap:** 0 Capterra ratings [3]. Collecting public case studies should come before any paid push.
- **Trust friction:** unsigned desktop builds trigger SmartScreen and Gatekeeper warnings, although SHA256 sums and Sigstore signatures are reported [1].
- **AGPL:** may worry some enterprise legal teams. A commercial license is mentioned but no price was found [1], [4].
- **Unverified:** a page summary suggested external pull requests are not merged. This was not confirmed and should not be repeated until it is checked against CONTRIBUTING docs.

## 7. Next steps

- Verify the current release and its date from GitHub Releases/PyPI, and set one canonical fact sheet.
- Research pricing pages for RIB, CostX and Autodesk estimating to complete row 5 of the competitor table.
- Draft three ICP one-pagers (DACH QS consultancy, Brazilian contractor estimator, mid-size UK QS) from section 4.

---

## Sources

1. OpenConstructionERP GitHub repository and README: https://github.com/datadrivenconstruction/OpenConstructionERP (read 2026-12-02); website https://openconstructionerp.com ; modules https://github.com/datadrivenconstruction/OpenConstructionERP/blob/main/MODULES.md
2. OpenConstructionERP documentation index (Algolia DocSearch): https://docsearch.algolia.com/mcp/docs/repo/datadrivenconstruction/openconstructionerp
3. Capterra listing: https://www.capterra.co.uk/software/1108824/OpenConstructionERP
4. PyPI package pages: https://pypi.org/project/openconstructionerp/ and https://pypi.org/project/openconstructionerp/6.8.0/
5. Bluebeam official pricing: https://www.bluebeam.com/pricing/
6. Third-party Bluebeam pricing: https://www.capterra.com/p/121586/Bluebeam-PDF-Revu/pricing/ ; https://www.drawboard.com/blog/bluebeam-pricing
7. Procore pricing (official): https://www.procore.com/pricing ; https://www.procore.com/jobsite/understanding-procores-pricing-model
8. Third-party Procore estimates: https://projul.com/blog/procore-pricing-analysis-2026/ ; https://www.getonecrew.com/post/procore-pricing
9. OpenProject BIM: https://www.openproject.org/docs/bim-guide/ ; https://www.openproject.org/blog/openproject-bim-10-5/ ; https://openproject.org/bim-project-management/
10. G2 listing: https://www.g2.com/products/openconstructionerp/reviews
11. Enterprise DNA Procore alternatives: https://enterprisedna.co/directories/alternatives/procore/
12. RICS, Data and technology for QS and cost managers: https://www.rics.org/news-insights/research-and-insights/power-of-data-and-technology-for-quantity-surveyors-and-cost-managers
13. RICS Digitalisation in construction report: https://rics.org/news-insights/digitalisation-in-construction-report
14. Construction Economics and Building (2025), QS software implementation: https://epress.lib.uts.edu.au/journals/index.php/AJCEB/article/view/9191/8633
