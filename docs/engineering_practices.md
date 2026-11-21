# Engineering practices

## Branching and reviews (O-01)
- `main` is protected: changes land only through pull requests, and the `lint` and `test`
  CI checks must pass before merge. No direct pushes, including by the owner.
- One branch and one PR per tracker task: `<type>/<ID>-<slug>`, e.g. `feat/T-12-silver-orders`.
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/),
  enforced locally by a `commit-msg` hook: `feat(silver): dedupe geolocation to zip centroid`.
- Merge with **squash** so each task is one commit on `main`; the PR title becomes that
  commit, so PR titles are conventional too.

## What CI checks (O-02, O-03)
- `lint`: every pre-commit hook (ruff lint + format, sqlfluff, nbstripout, gitleaks, YAML/TOML).
- `test`: `pytest` unit tests with coverage, from the locked environment (`uv sync --locked`).

## Dependencies (O-04)
- `pyproject.toml` declares dependencies; `uv.lock` pins every version, so CI and laptops match.
- Dependabot opens weekly PRs for Python packages and GitHub Actions; they go through CI like any PR.

Sections for deploys (O-13), data contracts (O-09), and model promotion (O-17) are added
when those tasks ship (O-20).
