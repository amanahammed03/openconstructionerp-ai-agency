# Installed AI employees

Each employee kit from https://github.com/markfulton/ai-employees is installed
into its own folder here. The installer writes the genuine `.installed.json`
in each folder. Do not create or edit those files by hand.

```bash
npx ai-employees --help            # check the exact kit IDs first
npx ai-employees hire chief-of-staff        --to ./agency/chief-of-staff
npx ai-employees hire gtm-engineer          --to ./agency/gtm-engineer
npx ai-employees hire <seo-kit-id>          --to ./agency/seo-aeo
npx ai-employees hire web-dev               --to ./agency/web-dev
npx ai-employees hire social-media          --to ./agency/social-media
npx ai-employees hire ad-manager            --to ./agency/ad-manager
npx ai-employees hire customer-satisfaction --to ./agency/customer-satisfaction
npx ai-employees hire sales                 --to ./agency/sales
```

Kit IDs above are a best guess from the role names. Use the IDs that
`--help` prints, and update `"kit"` in `config/agents.json` to match.

After hiring, open Claude Code in each folder, run its `INSTALL-PROMPT.md`,
then add the reporting block from `docs/employee-reporting-contract.md` so the
employee writes its daily report for the Chief.
