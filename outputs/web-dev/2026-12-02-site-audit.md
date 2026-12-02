# OpenConstructionERP: Website and Docs Audit (Read-only)

**Date:** 2026-12-02
**Author:** Web Developer, independent academic AI marketing agency (course project; not affiliated with the product)
**Scope:** Public pages only: the GitHub repo and README, openconstructionerp.com (home, /docs, /download, /install-help, /demo, /privacy-policy, robots.txt, sitemap.xml), the PyPI JSON API and the GitHub releases API. Nothing was changed, submitted or signed into.

**Method note:** Pages were read with an automated fetcher. Long pages (home, docs, README) were read word for word only for roughly the first 40,000 characters, and the rest came back as a summary. Every issue below rests on the word-for-word text or on a direct HTTP result. Claims that appeared only in a summary are marked "unverified". JavaScript-rendered content was not executed.

## 1. Snapshot (verified facts)

| Item | Value | Source |
|---|---|---|
| Latest GitHub release | v20.6.2, published 2026-11-30T18:41:56Z | [S5] |
| Latest PyPI version | 20.6.2, requires Python >=3.12 | [S6] |
| Homepage version badge | "v20.6.2 · shipped 2026-11-18" | [S2] |
| Download page version | "v19.4.0 · 2026-11-13" | [S4] |
| Docs page version | "v19.3.0" | [S3] |
| Licence | AGPL-3.0 | [S1] |
| robots.txt | Allows /, links to sitemap.xml | [S9] |
| sitemap.xml | Sitemap index with 39 child sitemaps, lastmod 2026-12-01 | [S10] |
| Privacy policy | Loads; "Effective and last updated: April 18, 2026" | [S11] |

Things that work well: the release and PyPI versions match, the sitemap and robots.txt are in place, there's a privacy policy, the repo carries the usual community files (CONTRIBUTING, SECURITY, CODE_OF_CONDUCT, CHANGELOG, CITATION.cff, llms.txt), and both the download and install-help pages say up front that the installers are unsigned [S1][S4][S8].

## 2. Issue list (prioritised)

Severity: **P1** stops a user from installing or misleads them about the product. **P2** is a visible inconsistency that hurts trust. **P3** is polish.

### P1: blocks or misleads users

1. **Homepage one-line installer URL returns 404.** The homepage shows `curl -fsSL https://openconstructionerp.com/install.sh | sh`, but https://openconstructionerp.com/install.sh returns 404 Not Found [S2][S12]. The docs page uses the GitHub raw script with `| bash` instead [S3]. *Fix:* point the homepage at the working GitHub raw URL, or serve or redirect `/install.sh`.
2. **The download page offers an old version.** The download page's main button gives v19.4.0 [S4], but the latest release is v20.6.2 [S5][S2]. First-time users get a build three releases behind. *Fix:* read the version from the GitHub "latest release" API, or update it as a step in the release checklist.
3. **The docs say they are v19.3.0.** The docs header and "v19.3.0 highlights" lag the current release [S3]. *Fix:* make the version header dynamic and add a "last updated" date.
4. **The pip command on the download page is wrong.** It reads `pip install openconstructionerp openconstructionerp`, with the package name repeated [S4]. The README and PyPI say `pip install --upgrade openconstructionerp` [S1][S6]. *Fix:* correct the command.
5. **The homepage's "one command" Docker claim doesn't hold.** The homepage shows `docker compose up -d` on its own [S2]. Install-help says Compose stops unless `.env` secrets are set ("POSTGRES_PASSWORD must be set") [S8]. *Fix:* show the full sequence, or link to install-help.
6. **The Linux status on the download page contradicts itself.** The page says "Native .deb, .rpm and .AppImage are still building." and also links v19.4.0 `.deb`, `.rpm` and `.AppImage` files [S4]. *Fix:* remove the stale sentence.

### P2: inconsistent claims that hurt trust

7. **Module count varies.** The GitHub About text says "190+ modules" [S1], the README says "240+" [S1], and the homepage, docs and download page say "225+" [S2][S3][S4].
8. **Language count varies.** The About text says "44 languages" and a README badge says "45" [S1], while the docs say "Select from 20 available languages" and cost descriptions come "in up to 9 languages" [S3]. These may count different things (UI locales, docs, cost data), but no page says which is which.
9. **Market and region counts vary.** The About text says "40+ markets" [S1], the homepage says "48 markets" [S2], and the docs say "40+ regions" and "48 market editions" [S3].
10. **The docs cost-region table looks like one placeholder value.** It shows "55,719" for each of eight regions, including Germany, the UK and the US [S3]. The homepage's list of cost bases has no separate Germany, UK or US base [S2]. *Fix:* check the table and correct it.
11. **macOS installer size conflicts between pages.** The download page says "0.8 to 0.9 GB" [S4] and install-help says "about 640 MB" [S8]. Disk requirements also differ: the homepage says "2 GB of disk" and the download page "About 3 GB" [S2][S4].
12. **Install-help references old versions.** It has a video "recorded with version 17.7.1", Docker tags "19.0.0, 18.5, latest", and upgrade notes for 19.0.0 [S8].
13. **The README "Live demo" link goes to the homepage,** but a real hosted demo exists at /demo ("Free demo access", request-access form) [S1][S13]. *Fix:* link the README to https://openconstructionerp.com/demo.
14. **The homepage "Star it on GitHub" link goes to the organisation page** (github.com/datadrivenconstruction), not the repo [S2]. Each click from it loses a likely star.

### P3: polish

15. **The download page's footer has no privacy, terms or imprint links.** Its footer lists only Home, Docs, Installation help, Releases and GitHub, and the install-help footer has the same gap [S4][S8]. The privacy page itself exists [S11].
16. **Text that depends on JavaScript.** The fetched HTML contains "Detecting your platform…" and "Reading latest release…", and the post-download dialog shows empty version and size fields ("OpenConstructionERP · ·") with "run:" followed by no command [S4]. These may fill in when JavaScript runs, which I did not check. Add server-side fallbacks so crawlers and no-JS readers see real content.
17. **The Docker block has no Windows caveat.** The download page's Docker steps use `openssl` and `$(...)`, which install-help says don't work in Windows PowerShell [S4][S8].
18. **Video counts disagree.** The docs say "Videos: 12" for the German playlist, and install-help says "8 published" [S3][S8].
19. **Unverified (summary only):** the homepage's "Cookie preferences" link reportedly points to `#`, and a cookie banner reportedly mentions Google Analytics while the page says "No telemetry by default" [S2]. Needs a manual check in a browser.
20. **Meta descriptions:** not found by the fetcher on any page [S2][S3][S4][S8]. The fetcher may simply not expose them, so check with view-source before treating this as an issue.

## 3. Suggested quick wins (drafts only, for the client to decide)

- Use one "facts" source, a JSON file of counts and the current version, for the README, GitHub About, homepage, docs and download page. That fixes issues 2, 3 and 7 to 12 at the root.
- Add a release-checklist step: update the download page, docs header and install-help Docker tags.
- Fix the three broken commands (issues 1, 4 and 5) first. They are one-line edits that directly affect installs.

## Sources

- [S1] GitHub repo and README: https://github.com/datadrivenconstruction/OpenConstructionERP ; https://raw.githubusercontent.com/datadrivenconstruction/OpenConstructionERP/main/README.md
- [S2] Homepage: https://openconstructionerp.com
- [S3] Docs: https://openconstructionerp.com/docs
- [S4] Download: https://openconstructionerp.com/download
- [S5] GitHub latest release API: https://api.github.com/repos/datadrivenconstruction/OpenConstructionERP/releases/latest
- [S6] PyPI JSON: https://pypi.org/pypi/openconstructionerp/json
- [S8] Install help: https://openconstructionerp.com/install-help
- [S9] robots.txt: https://openconstructionerp.com/robots.txt
- [S10] Sitemap: https://openconstructionerp.com/sitemap.xml
- [S11] Privacy policy: https://openconstructionerp.com/privacy-policy
- [S12] Homepage installer URL (returned 404): https://openconstructionerp.com/install.sh
- [S13] Demo: https://openconstructionerp.com/demo

All pages accessed 2026-12-02. [S7] intentionally unused.
