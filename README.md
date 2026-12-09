# tekton-python-demo

A minimal Flask app used to learn OpenShift Pipelines (Tekton). A push to `main`
triggers a pipeline that lints (ruff), tests (pytest), builds the image (buildah) and
deploys it to the `pipelines-demo` project on CRC.

Managed with [uv](https://docs.astral.sh/uv/):

```bash
uv sync                          # create .venv from uv.lock
uv run ruff check .
uv run ruff format --check .
uv run pytest -v
uv run flask --app app run --port 8080
```

Commit `uv.lock`. The pipeline runs `uv sync --locked`, which fails if the lock is out of
date with `pyproject.toml`.
