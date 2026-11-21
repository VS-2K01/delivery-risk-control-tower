# Secrets handling

**Rule: no secret ever lands in git, a notebook cell, a log line, or a commit message.**

| Where code runs | Where secrets live | How code reads them |
|---|---|---|
| Laptop | `.env` (git-ignored, copied from `.env.example`) | env vars |
| GitHub Actions | Repo Settings > Secrets and variables > Actions | `${{ secrets.NAME }}` mapped to env vars |
| Databricks | Secret scope (`databricks secrets create-scope delivery-risk`) | `dbutils.secrets.get("delivery-risk", "<key>")` |
| Airflow (Docker) | Airflow Connections / env vars from `.env` | `Connection` / env vars |

## Guardrails in this repo
1. `.gitignore` blocks `.env`, `.databrickscfg`, keys, and data files.
2. pre-commit runs **gitleaks** (with a Databricks `dapi...` token rule in `.gitleaks.toml`)
   and `detect-private-key` on every commit; CI re-runs them on every PR.
3. **nbstripout** removes notebook outputs, a common way tokens and data samples leak.
4. Before shipping (C-22): `gitleaks git --log-opts="--all" .` over the full history.

## If a secret is committed
1. **Revoke it first** (Databricks: User Settings > Developer > Access tokens > revoke).
   Rewriting history does not un-leak a token that was pushed to a public repo.
2. Issue a new token and store it only in the places in the table above.
3. Remove it from history (`git filter-repo`) and force-push, then note it in the PR.
