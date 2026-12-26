# careers-assistant

Optional careers guidance, local fallback and model integration.

The only business data dependency is GET /v1/jobs on the public catalog interface. The service has no database credentials. Only this container receives model credentials. No hiring writes are permitted. Test against a catalog fixture or use the coordinated local stack.

## Local development

Use Python 3.12. The following commands run from this repository root.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.lock
make test
make contract
```

The Docker build context is this directory only. Run `docker build -t careers-assistant:dev .` for an isolated build. To run with other locally released images use `make dev SERVICE=assistant` in careers-platform. Use the same version of the contracts across development and CI. The provider contract lives in contracts/openapi.json. Run make contract after a deliberate interface change, review compatibility, then run make test. Supply environment variables through the runner. Do not use placeholder values as keys.

Owner group — ai. Review changes through a pull request with a passing test and build. Update CODEOWNERS with actual team handles before enabling hosted review rules. Keep synthetic test data separate from real applicant information.
