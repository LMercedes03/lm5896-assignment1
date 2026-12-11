# Rekor monitor

[![Build status](https://github.com/LMercedes03/lm5896-assignment1/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/LMercedes03/lm5896-assignment1/actions/workflows/ci.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/LMercedes03/lm5896-assignment1/badge)](https://scorecard.dev/viewer/?uri=github.com/LMercedes03/lm5896-assignment1)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/17994/badge)](https://www.bestpractices.dev/projects/17994)

This is my CS-GY 9223 Rekor monitor project. It checks an artifact's signature and Rekor inclusion proof, fetches a log checkpoint, and compares an older checkpoint with a newer one.

## Install

Use Python 3.11 or newer:

```sh
python -m pip install lm5896-rekor-monitor
rekor-monitor --help
```

To work from this repository, install the project and its development tools with Poetry:

```sh
poetry install
poetry run rekor-monitor --help
```

The verification commands need an internet connection to reach Rekor. Run them from a directory where checkpoint files can be saved.

## Run it

Fetch a checkpoint:

```sh
rekor-monitor -c
```

This saves `checkpoint.json` and a second file named with the tree ID and size, so an older checkpoint is kept when a new one is fetched.

Check an artifact against its Rekor entry:

```sh
rekor-monitor --inclusion <LOG_INDEX> --artifact <ARTIFACT_PATH>
```

Compare an older checkpoint with Rekor's current checkpoint:

```sh
rekor-monitor --consistency --tree-id <TREE_ID> --tree-size <TREE_SIZE> --root-hash <ROOT_HASH>
```

Use the values from the older saved checkpoint for that last command. The installed package can also be run with `python -m rekor_monitor`. In a Poetry environment, the original `poetry run python main.py` command still works.

## Development

The Python package is in `src/rekor_monitor/`. Tests stay in `tests/` and are excluded from the wheel. Ruff, mypy, Bandit, pytest, and CycloneDX are development dependencies; installed users only receive the runtime dependencies, requests and cryptography.

Run the tests with `poetry run pytest`. The other checks are listed in CONTRIBUTING.md.

## Build and check the wheel

```sh
poetry build
```

Generated packages are saved in `dist/`, which is ignored by Git. Before publishing, install the wheel in a fresh virtual environment and run `rekor-monitor --help` and a checkpoint fetch from outside the source checkout. Confirm that `pip check` passes and that development tools are not installed.

## GitHub Actions

CI runs on pull requests targeting `main` and on pushes to `main`. It checks formatting, lint, Python security issues, secrets, and tests. Tests must reach at least 75% coverage, and the XML coverage report is saved with the workflow run.

To make a release, update the version in `pyproject.toml`, merge the change into `main`, then push a matching tag such as `v0.3.2`. The CD workflow builds the wheel and source distribution, generates a CycloneDX SBOM from a separate environment containing the installed wheel and its runtime dependencies, and creates a GitHub SBOM attestation for the wheel. The packages, SBOM, and attestation bundle are uploaded to the workflow run and the GitHub release.

OpenSSF Scorecard runs after pushes to `main` and weekly. Its published results update the Scorecard badge above.

## SBOM and release verification

Download the wheel from a GitHub release and verify its SBOM attestation:

```sh
gh attestation verify lm5896_rekor_monitor-0.3.2-py3-none-any.whl \
  --repo LMercedes03/lm5896-assignment1 \
  --signer-workflow LMercedes03/lm5896-assignment1/.github/workflows/cd.yml \
  --predicate-type https://cyclonedx.org/bom
```

The automated release uses the GitHub workflow's signing identity. The matching release contains the wheel, source distribution, SBOM, and verification bundle. These generated files are not committed to the source repository.

## Verification limits

The monitor's signature check uses the public key in the certificate returned with the log entry. It does not validate that certificate's trust chain or a signed Rekor checkpoint. Release attestations are verified separately with GitHub CLI.

## License

LICENSE covers the original contributions by Leonard Mercedes. Code from the NYU course starter template is not covered by that license.
