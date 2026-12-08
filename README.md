# Rekor monitor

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

## SBOM and release verification

Generate a CycloneDX JSON SBOM from the fresh environment containing the installed wheel and its runtime dependencies. For example, in Windows Git Bash:

```sh
poetry run cyclonedx-py environment .tools/wheel-test/Scripts/python.exe --output-reproducible --output-file dist/lm5896_rekor_monitor-0.3.0.sbom.json
```

Create an attestation with the SBOM as the predicate and the wheel as its subject:

```sh
cosign attest-blob --type cyclonedx --predicate dist/lm5896_rekor_monitor-0.3.0.sbom.json --bundle dist/lm5896_rekor_monitor-0.3.0.sigstore.json dist/lm5896_rekor_monitor-0.3.0-py3-none-any.whl
```

Verify the attestation against the exact wheel, using the identity selected during signing:

```sh
cosign verify-blob-attestation --type cyclonedx --bundle dist/lm5896_rekor_monitor-0.3.0.sigstore.json --certificate-identity lm5896@nyu.edu --certificate-oidc-issuer https://accounts.google.com dist/lm5896_rekor_monitor-0.3.0-py3-none-any.whl
```

The matching GitHub release contains the wheel, SBOM, and verification bundle. The wheel and SBOM are generated release files and are not committed to the source repository.

## Verification limits

The monitor's signature check uses the public key in the certificate returned with the log entry. It does not validate that certificate's trust chain or a signed Rekor checkpoint. This limitation concerns the monitor itself; Cosign separately verifies the release attestation.

## License

LICENSE covers the original contributions by Leonard Mercedes. Code from the NYU course starter template is not covered by that license.
