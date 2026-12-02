# SEO/AEO Report: Keyword Research, Draft Article and Answer-Engine FAQ for OpenConstructionERP

**Date:** 2026-12-02
**Author:** SEO/AEO Specialist (academic AI marketing agency, course project; not affiliated with OpenConstructionERP or DataDrivenConstruction)
**Status:** Draft for internal review. Nothing has been published, submitted or sent.

---

## 1. Keyword research

**Method and limits.** No paid keyword tool was used, so **search volumes and difficulty scores were not found** and are not estimated here. Instead, each candidate query was run through a public web search on 2026-12-02. I recorded who appears in the results and whether OpenConstructionERP (OCERP) already shows up. "Field" below describes those results; it is not a volume metric.

| # | Target query (intent) | Field seen in results on 2026-12-02 | OCERP present? | Priority |
|---|---|---|---|---|
| 1 | open source construction estimating software BOQ (commercial investigation) | OCERP PyPI pages dominate; also the older SourceForge "Estimate" project [3][6] | Yes, but via PyPI version pages, not the website | **High**: win it with a canonical page on the website |
| 2 | free open source construction ERP self-hosted (commercial) | Generic ERP listicles (Geekflare, Fuzen), MyCompany ERP, OCERP on G2/Capterra/SourceForge [7][8][9] | Yes, through directories | **High** |
| 3 | open source IFC quantity takeoff software (informational/tool) | Bonsai (OSArch wiki), PQTO (academic), OpenTakeoff, commercial PriMus IFC [10][11] | Only via an aggregator | **High**: a gap OCERP can fill |
| 4 | GAEB XML export free BOQ software (DACH, transactional) | Dangl IT converter, GAEB-Online, a paid Odoo module [12][13] | Only via an aggregator | **Medium-High**: niche, so likely winnable |
| 5 | open source alternative to Procore / Bluebeam (comparison) | Capterra, GetApp, Fieldwire and Projul "alternatives" lists [14][15] | No | **Medium**: crowded with directory and vendor pages |
| 6 | CWICR construction cost database (branded/informational) | DDC CWICR repo mirrors and aggregators; no official landing page found [16] | Indirectly | **Medium**: own the term on the website |

**Supporting long-tail and answer-engine questions** (drafted from the product's feature set [1]; volumes not found): "how to create a BOQ from an IFC model", "free DIN 276 cost estimating software", "self-hosted alternative to cloud construction software", "Revit quantity takeoff without Revit", "what is 5D BIM cost estimation".

**Key finding.** For queries 1 to 4 the product appears mostly through third-party pages: PyPI version pages, aggregators and directories. Search results also give it conflicting version numbers and cost item counts (for example "55,000+" on PyPI [3] against "120K+" in the README [1]). The top job is to give search engines and answer engines **one canonical, current page per topic** on openconstructionerp.com.

---

## 2. Draft SEO article (target: query 1; secondary: query 3)

**Title tag (draft):** Open-Source Construction Estimating Software: From IFC Model to Priced BOQ
**Meta description (draft, ~150 chars):** OpenConstructionERP is free, self-hosted construction estimating software (AGPL-3.0): BIM/CAD takeoff, BOQ editor, cost databases and GAEB export.
**Slug:** /open-source-construction-estimating-software

### Open-source construction estimating software: from model to priced BOQ

Most estimating workflows still pass data between three tools: a PDF or CAD takeoff tool, a spreadsheet for the bill of quantities (BOQ) and a separate price book. Every handover is a chance for a quantity to drift away from the drawing it came from.

OpenConstructionERP is an open-source construction ERP that puts these steps in one self-hosted application. Its README describes it as covering "BOQ, BIM and CAD takeoff, 4D scheduling, 5D cost and tendering", and it is "Free under AGPL-3.0, no per-seat fees, your data stays on your server" [1].

**1. Take off quantities from models and drawings.** Quantities can be pulled "from IFC and Revit models" and "from DWG and PDF drawings" [1]. Because the BOQ sits in the same system, each line can be traced back to its source.

**2. Price from open cost data.** The project ships nine cost bases: "global CWICR plus eight national bases (China, Turkey, Brazil, Spain, Italy, Greece, Vietnam, Indonesia)" [1]. The README states "120K+ cost items" [1]. An earlier PyPI listing gives 55,000+ [3], so check the figure in the current release.

**3. Build and export the BOQ.** The editor is described as "spreadsheet-fast" with live totals and markups, and it exports to GAEB XML, Excel and PDF [1]. That makes it usable for tenders in German-speaking markets, where GAEB is the exchange format.

**4. Validate before issuing.** Rule sets for DIN 276, NRM and MasterFormat produce a quality score before an estimate goes out [1].

**5. Plan in 4D.** A Gantt programme can be linked to the model [1].

**Optional AI assistance.** You can connect your own LLM provider ("Anthropic, OpenAI, Gemini, Mistral, Groq, DeepSeek") for cost matching [1]. The project labels AI output as preliminary estimates [1].

**Getting started.** Install with `pip install --upgrade openconstructionerp && openconstructionerp`, which opens at `http://localhost:8080` with demo data. Desktop builds are also available for Windows, macOS (Apple Silicon) and Linux, plus Docker [1].

**Who it suits.** It fits estimators and quantity surveyors who want data control and local standards (DIN 276, GAEB, national cost bases) without per-seat licences. Weigh this against the self-hosting effort and the small number of public user reviews so far: Capterra shows no ratings [9].

*(Draft about 400 words. Internal link targets: /docs, live demo, MODULES.md. Add FAQPage and SoftwareApplication schema; do not add aggregateRating, because no verified ratings exist.)*

---

## 3. Answer-engine FAQ (draft, for FAQPage schema)

Each answer opens with a direct answer of under 50 words so an answer engine can quote it, and each one cites its source.

**Q: What is OpenConstructionERP?**
A: An open-source, self-hosted construction ERP covering BOQ, BIM and CAD takeoff, 4D scheduling, 5D cost and tendering, released under AGPL-3.0 by DataDrivenConstruction [1].

**Q: Is OpenConstructionERP free?**
A: Yes. The licence is AGPL-3.0 with "no per-seat fees" [1]. Self-hosting still means your own server and maintenance costs. Commercial licence pricing: not found.

**Q: Which file formats can it take off from?**
A: IFC and Revit models, and DWG and PDF drawings [1]. The README claims "6 CAD formats" but the full list was not found. DGN support: not found.

**Q: Can it export GAEB XML?**
A: Yes. The BOQ editor exports to GAEB XML, Excel and PDF [1]; the GAEB XML phase named is X83 [12].

**Q: Which cost databases are included?**
A: Nine cost bases: the global CWICR database plus national bases for China, Turkey, Brazil, Spain, Italy, Greece, Vietnam and Indonesia [1].

**Q: Does it use AI?**
A: Optionally. Users can connect an LLM provider such as Anthropic, OpenAI or Gemini for estimation help. The project calls AI suggestions preliminary estimates [1].

**Q: How do I install it?**
A: Run `pip install --upgrade openconstructionerp && openconstructionerp`, or use the desktop app (Windows, macOS Apple Silicon, Linux) or Docker [1].

**Q: How many languages does it support?**
A: The README says 45, including right-to-left Arabic, Urdu, Persian and Hebrew; the repo's About text says 44 [1].

---

## 4. Recommendations (next actions)

1. Publish one canonical **fact sheet** on the website covering version, cost item count and language count, so that PyPI, directories and AI answers stop quoting conflicting numbers [1][3].
2. Build landing pages for queries 3 (IFC takeoff) and 4 (GAEB export), where the field is thin.
3. Add an official CWICR landing page, because no official page ranked for that term [16].

---

## Sources

1. OpenConstructionERP GitHub repository and README (read 2026-12-02): https://github.com/datadrivenconstruction/OpenConstructionERP
2. OpenConstructionERP website: https://openconstructionerp.com
3. PyPI listing (older versions quoting 55,000+ items): https://pypi.org/project/openconstructionerp/ ; https://pypi.org/project/openconstructionerp/2.3.0/
4. Prior agency brief (internal): outputs/gtm-engineer/2026-12-02-market-brief.md
5. OpenConstructionERP docs index: https://docsearch.algolia.com/mcp/docs/repo/datadrivenconstruction/openconstructionerp
6. SourceForge "Estimate": https://sourceforge.net/projects/estimate/
7. Geekflare open source ERP: https://geekflare.com/open-source-erp ; Fuzen: https://fuzen.io/open-source-construction-management-software/
8. G2 listing: https://www.g2.com/products/openconstructionerp/reviews
9. Capterra listing: https://www.capterra.co.uk/software/1108824/OpenConstructionERP
10. Bonsai (OSArch wiki): https://wiki.osarch.org/bonsai/
11. OpenTakeoff: https://sourceforge.net/p/opentakeoff/ ; PriMus IFC: https://accasoftware.com/en/primus-ifc
12. Aggregator page quoting the README's GAEB X83 export: https://awesome.ecosyste.ms/projects/github.com%2Fdatadrivenconstruction%2Fopenconstructionerp
13. Dangl IT free GAEB converter: https://dangl-it.com/articles/convert-gaeb-files-with-the-free-gaeb-converter ; GAEB-Online: https://www.capterra.com/p/10045012/GAEB-Online-2025/ ; Odoo GAEB module: https://apps.odoo.com/apps/modules/19.0/gaeb_export_import_extended
14. Capterra Bluebeam alternatives: https://www.capterra.com/p/121586/Bluebeam-PDF-Revu/alternatives ; Fieldwire: https://www.fieldwire.com/blog/bluebeam-alternatives/
15. GetApp open source estimating: https://www.getapp.com/construction-software/construction-estimating/p/open-source/
16. DDC CWICR aggregator pages: https://www.beamforai.com/tools/datadrivenconstruction/OpenConstructionEstimate-DDC-CWICR ; https://relatedrepos.com/gh/datadrivenconstruction/OpenConstructionEstimate-DDC-CWICR
