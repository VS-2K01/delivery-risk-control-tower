# Changelog

All notable changes are recorded here. Format: [Keep a Changelog](https://keepachangelog.com/),
versions: one `v0.x` tag per milestone, `v1.0` at ship (O-19).

## [Unreleased]
### Added
- Repo scaffold (T-01): folder layout, `src/delivery_risk` package with config and logging.
- pre-commit hooks: ruff, sqlfluff, nbstripout, gitleaks, conventional commits (O-02).
- GitHub Actions CI: lint + pytest on every PR (O-03).
- `pyproject.toml` + `uv.lock`, Dependabot (O-04).
- MIT license, data license note, secrets-handling doc (O-05).
