# Workspace setup

Everything needed to go from nothing to a working project: accounts, local tools, the GitHub repository, the Databricks workspace and the dataset.

**Time needed:** about 1–2 hours.
**Finished when:** every box in the [checklist](#checklist) is ticked.

---

## Part A · Accounts

1. **GitHub:** sign up at https://github.com if you do not have an account. Use a personal email.
2. **Databricks Free Edition:** sign up at https://www.databricks.com/learn/free-edition. A workspace is created immediately.
3. Open the workspace and copy its address from the browser, for example `https://dbc-1234abcd-5678.cloud.databricks.com`. You need it in Part D.

## Part B · Local tools

| Tool | Check it works | Install |
|---|---|---|
| Git | `git --version` | https://git-scm.com/downloads |
| Python 3.11 or newer | `python --version` | https://www.python.org/downloads |
| Databricks CLI 0.205 or newer | `databricks -v` | See below |
| VS Code (optional) | | https://code.visualstudio.com, plus the Databricks extension |

**Databricks CLI:**

```bash
# macOS
brew tap databricks/tap
brew trust databricks/tap      # needed on Homebrew 6 and later
brew install databricks

# Windows
winget install Databricks.DatabricksCLI    # then restart the terminal

# Linux
curl -fsSL https://raw.githubusercontent.com/databricks/setup-cli/main/install.sh | sh
```

## Part C · GitHub repository

1. On GitHub, create a new repository called `ledger-risk-agent`. Leave it empty: no README, licence or .gitignore.
2. Unzip the project files, then from inside the folder:

```bash
git init
git add .
git commit -m "Project setup: skeleton, docs, bundle and CI"
git branch -M main
git remote add origin https://github.com/<your-username>/ledger-risk-agent.git
git push -u origin main
```

3. On GitHub, open the **Actions** tab. The `ci` workflow should run and pass within a minute or two.
4. **Choose visibility.** Private while you build, public when you are ready to show it.
5. **Protect `main`** (optional but good practice): *Settings → Branches → Add rule*, require a pull request and passing checks before merging.

From now on, every change goes through a branch and a pull request:

```bash
git checkout -b feature/short-description
# make changes
git add . && git commit -m "Describe the change"
git push -u origin feature/short-description
# open a pull request on GitHub, check CI passes, merge
```

## Part D · Connect the CLI to Databricks

```bash
databricks auth login --host https://<your-workspace-url>
```

A browser window opens for you to sign in. Then check it worked:

```bash
databricks current-user me
```

In `databricks.yml`, replace both `https://<your-workspace-url>` placeholders with your workspace address.

## Part E · Create the schemas and volume

Free Edition gives you one catalog, called `workspace`. The project keeps each layer in its own schema, with a `dev_` prefix so a `prod_` set can be added later without clashing.

| Schema | Holds |
|---|---|
| `dev_raw` | The `landing` volume, with files exactly as downloaded |
| `dev_bronze` | The raw ledger as text, nothing dropped |
| `dev_silver` | The typed, validated ledger, with labels kept separate |
| `dev_gold` | Rule hits, features, scores and the review queue |

1. In Databricks, open **SQL Editor**.
2. Paste the contents of [`scripts/setup_workspace.sql`](../scripts/setup_workspace.sql) and run it.
3. Check the four schemas appear under **Catalog → workspace**.

## Part F · Upload the dataset

1. Download `journal_entries_4203.csv` from https://doi.org/10.5281/zenodo.22014653.
2. In Databricks, go to **Catalog → workspace → dev_raw → Volumes → landing**.
3. Click **Upload to this volume** and select the file.
4. The file should now be at `/Volumes/workspace/dev_raw/landing/journal_entries_4203.csv`.

Never commit the dataset to Git. The `.gitignore` blocks `.csv` files to prevent accidents.

## Part G · Deploy and run the smoke test

From the project folder:

```bash
databricks bundle validate             # checks the config
databricks bundle deploy -t dev        # uploads code and creates the job
databricks bundle run smoke_test -t dev
```

The job checks the schemas and file exist and prints the row count. **Expected:** 256,232 data rows.

In development mode, the job appears in **Jobs & Pipelines** with a `[dev your-name]` prefix, so it cannot be confused with a production job.

## Part H · Link the repo inside Databricks (optional)

So you can edit code in the browser and keep it in Git:

1. In Databricks, go to **Workspace → your user folder → Create → Git folder**.
2. Paste the repository URL and choose GitHub as the provider.
3. If the repository is private, add a GitHub personal access token under **Settings → Linked accounts**.

Use the Git folder for exploring. Deploy with the bundle, so what runs always matches what is in `main`.

## Checklist

- [ ] GitHub and Databricks Free Edition accounts created
- [ ] Git, Python and the Databricks CLI installed
- [ ] Repository pushed to GitHub, and the CI workflow passes
- [ ] CLI logged in, `databricks current-user me` shows your account
- [ ] Workspace address added to `databricks.yml`
- [ ] Four `dev_` schemas and the `landing` volume created
- [ ] Dataset uploaded to the volume
- [ ] `databricks bundle run smoke_test -t dev` reports 256,232 rows
- [ ] Progress log updated

## Troubleshooting

| Problem | Likely cause | Fix |
|---|---|---|
| `databricks: command not found` | CLI not on the path | Restart the terminal, or reinstall |
| `bundle validate` complains about the host | Placeholder still in `databricks.yml` | Paste your workspace address in both places |
| Smoke test: missing schemas | Setup SQL not run, or run in another catalog | Re-run `scripts/setup_workspace.sql` |
| Smoke test: file not found | Uploaded to the wrong volume, or renamed | Check the exact path in Part F |
| Row count is not 256,232 | Different dataset version, or a cut-off upload | Download again and compare file sizes |
| Job fails with a quota message | Free Edition usage limit reached | Wait for the limit to reset |
