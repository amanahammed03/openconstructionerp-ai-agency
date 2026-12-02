# Prospect List and Outreach Drafts: OpenConstructionERP

**Date:** 2026-12-02
**Author:** Sales Rep (academic AI marketing agency, course project; not affiliated with OpenConstructionERP or DataDrivenConstruction)
**Status:** Drafts only. Nothing has been sent, posted or submitted. Organisations only; no named people were collected.

---

## 1. What we are selling (verified from the repo)

- "Open-source construction ERP - BOQ, PDF/CAD/BIM takeoff, AI cost matching" (repo description) [1].
- "Free under AGPL-3.0, no per-seat fees, your data stays on your server." Self-hosted as a desktop app, through `pip`, or in Docker [1].
- BOQ editor with GAEB XML, Excel and PDF export. Takeoff from IFC, Revit, DWG and PDF. Validation against DIN 276, NRM and MasterFormat. Cost bases for 40+ markets, including Italy, Spain, Brazil and others [1].
- AI suggestions are described as "preliminary estimates" that need professional verification [1].
- **Known weaknesses for outreach:** almost no third-party reviews (0 Capterra ratings) and unsigned desktop builds [2]. Public figures conflict: 44 vs 45 languages, several version numbers [1], [2]. Drafts therefore quote no counts.

## 2. Qualification tests used

| Id | Test |
|---|---|
| T1 | Does cost planning, QS or estimating work (the core use case) |
| T2 | Public evidence of BIM/IFC-linked or digital cost work |
| T3 | Works in a standard the product supports (NRM, DIN 276/GAEB, or a bundled national cost base) |
| T4 | Signals that an open, vendor-neutral or self-hosted tool would appeal (research, public sector, open-source work) |
| T5 | Can act as a channel to many estimators (association, community, university) |

## 3. Prospect list (company level)

Evidence was read from search-result extracts on 2026-12-02 unless noted. Where I did not open a full page, the claim is marked "per extract".

| # | Organisation | Type / country | Passed | Failed / unknown | Strongest evidence (source) | Fit |
|---|---|---|---|---|---|---|
| 1 | **Pick Everard** | Multidisciplinary consultancy, UK | T1, T2, T3 (UK, so NRM inferred) | T4 unknown | Its cost consultants "use BIM cost management software integrated with the design process" (per extract) [3] | High: a direct buyer persona; open question is whether they would replace an incumbent tool |
| 2 | **Hampshire County Council, Hampshire Engineering Services (Cost Management)** | Public-sector in-house QS team, UK | T1, T3, T4 (public body; data control matters) | T2 not found | Runs "an in-house team of professional Quantity Surveyors who provide accurate cost estimates during the pre-construction phase" (per extract) [4] | Medium: no licence fees and self-hosting fit public budgets; procurement and AGPL review may slow things |
| 3 | **BTG Eddisons** | QS and building consultancy, UK | T1, T3 | T2 not found, T4 unknown | Self-described national coverage through "35 offices backed by 550 surveyors" (per extract) [5] | Medium-low: scale is attractive, but no BIM/digital-cost signal was found |
| 4 | **List Digital GmbH / LIST Gruppe** | Construction company and digital unit, Germany | T1, T2, T3 (DIN 276), T4 (publicly funded research) | none found | Project partner on "BIM-Effizienz", a BBSR/Zukunft Bau research project on cost management based on object-oriented building models [6], [7] | High: DIN 276 + 5D research; a good pilot or reference candidate |
| 5 | **University of Wuppertal, BIM Institute / DPBB chair** | University, Germany | T2, T4, T5 | T1 (research, not a buyer) | Co-partner on the same BIM-Effizienz project [7] | Medium: an academic channel for DIN 276/GAEB teaching and pilots |
| 6 | **Politecnico di Milano, IFC cost estimation researchers** | University, Italy | T2, T3 (Italian cost base bundled [1]), T4, T5 | T1 (research) | Papers note "no BIM software allow[s] to write these new cost entities", which is why they used IfcOpenShell [8], [9] | Medium-high: their stated gap matches the product's IFC-to-BOQ pitch; a possible case-study partner |
| 7 | **Society of Chartered Surveyors Ireland (SCSI)** | Professional body, Ireland | T1, T2, T5 | T3 (Irish measurement rules not verified as supported) | Published a SCSI/TU Dublin BIM guide that covers "Generate a BIM Quantity Dump" and early cost estimates [10] | Medium: a channel to QS practices; approach as an educational resource, not a sale |
| 8 | **OSArch community** | Open-source AEC community, global | T2, T4, T5 | T1 (community, not a buyer) | Members discuss linking IFC to NRM and list requirements for an estimating tool linked to a cost database [11], [12] | Medium: early adopters and contributors; needs a technical, non-salesy post |

**Excluded on purpose:** OrçaFascio (OrçaBIM), a Brazilian vendor whose plugin turns Revit quantities into SINAPI budgets [13]. It is a competitor, not a prospect. Brazilian contractors are a strong segment on paper (SINAPI is bundled [1]), but today's sweep found only academic theses, not named firms (not found). The next sweep should target them.

**Honest count:** 8 organisations, 0 named contacts. The drafts below go to a generic role inbox or contact form until a member approves contact research.

## 4. Outreach drafts (not sent)

Every draft discloses the academic context and makes no performance claims.

### Draft A: UK QS consultancy (prospects 1, 3)
**Subject:** An open-source option for model-linked BOQs (student project question)

> Hello,
>
> I'm part of a university marketing course that is studying OpenConstructionERP, an AGPL-licensed, self-hosted tool for BOQs and takeoff. We are not affiliated with the project. Your site says your cost team already works with BIM-integrated cost software, so we would value a practitioner's view.
>
> The tool takes quantities from IFC, Revit, DWG and PDF, keeps each one linked to its source element, and validates against NRM. There are no per-seat fees.
>
> Would someone on your cost team spend 15 minutes telling us what an open tool would need to prove before a firm like yours would trial it? We are asking for feedback, not selling a licence.
>
> Thank you,
> [Student name], [Course / University]

### Draft B: German contractor / research partner (prospect 4, cc'ing prospect 5 as a separate note)
**Subject:** BIM-Effizienz and an open-source DIN 276 tool

> Guten Tag,
>
> We read about your work on the BIM-Effizienz project on cost management based on object-oriented models. As part of a university course project, not affiliated with the vendor, we are studying OpenConstructionERP. It is a self-hosted, AGPL tool with a BOQ editor, GAEB XML export and DIN 276 validation.
>
> We would like to ask how your findings on model-based cost planning compare with what an open tool offers today. Could you suggest the right contact for a short conversation?
>
> Mit freundlichen Grüßen,
> [Student name], [Course / University]

### Draft C: Academic research group (prospect 6)
**Subject:** Your IfcCostItem gap and an open-source BOQ tool

> Dear research team,
>
> Your papers note that no BIM authoring software could write IFC cost entities, so you turned to IfcOpenShell. For a course project (not affiliated with the vendor), we are looking at OpenConstructionERP, an AGPL tool that links takeoff from IFC models to BOQ positions and ships an Italian cost base.
>
> Would you be open to a brief call on whether it could serve as a test bed for your IFC cost-estimation work? We would share our notes with you.
>
> Kind regards,
> [Student name], [Course / University]

### Follow-up (any draft, day +7, as a new message, never a reply into a thread)
> Hello again. A short follow-up to my note last week about an open-source BOQ tool for our course project. If the timing is wrong, no reply is needed, and thank you either way.

## 5. Next steps

1. With member approval, find a public role inbox or contact page for prospects 1, 4 and 6. Collect no personal data beyond that.
2. Run a Brazil sweep for named contractors or orçamentistas that publicly use SINAPI with BIM.
3. Open the full pages behind the "per extract" rows to confirm each quote verbatim before any draft is used.

---

## Sources

1. OpenConstructionERP GitHub repository and README (read 2026-12-02): https://github.com/datadrivenconstruction/OpenConstructionERP ; website https://openconstructionerp.com
2. Agency GTM market brief, 2026-12-02 (cites Capterra https://www.capterra.co.uk/software/1108824/OpenConstructionERP): outputs/gtm-engineer/2026-12-02-market-brief.md
3. Pick Everard, quantity surveyors / cost management: https://www.pickeverard.co.uk/services/quantity-surveyors/
4. Hampshire County Council, Hampshire Engineering Services, Cost Management: https://www.hants.gov.uk/business/hampshireengineeringservices/whatwedo/projectdeliveryservices/costmanagement
5. BTG Eddisons, cost consultancy: https://www.eddisons.com/projects-and-developments/quantity-surveying-and-cost-consultancy
6. LIST, BIM-Effizienz final report (PDF): https://www.list-gruppe.de/fileadmin/user_upload/Referenzen/BIM-Effizienz_ITP/BIM_Effizienz_Endbericht_LIST.pdf
7. University of Wuppertal DPBB, BIM-Efficiency project: https://dpbb.uni-wuppertal.de/en/research/completed-research-projects/bim-efficiency/ ; https://biminstitut.uni-wuppertal.de/en/research/completed-research-projects/bim-effizienz/
8. Cassandro et al., ITcon 2024: https://www.itcon.org/papers/2024_58-ITcon-SI-Cassandro.pdf
9. Politecnico di Milano, CIB W78 2024 paper 116: https://re.public.polimi.it/retrieve/0ace2925-718b-4de4-a078-f66420804682/CIBw78-2024-paper_116.pdf
10. SCSI / TU Dublin BIM Information Guide: https://scsi.ie/wp-content/uploads/2021/02/SCSI-TU-Dublin-BIM-Information-Guide.pdf
11. OSArch community thread (BlenderBIM / CharonIFC, NRM linking): https://community-test.osarch.org/thread/160/p1
12. OSArch community comments: https://community.osarch.org/discussion/comment/5780 ; https://community.osarch.org/discussion/comment/3196
13. OrçaFascio, OrçaBIM: https://orcafascio.com/orcabim/
