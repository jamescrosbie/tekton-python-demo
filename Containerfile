# Red Hat's UBI Python image: runs as non-root and works with OpenShift's random UIDs.
FROM registry.access.redhat.com/ubi9/python-312

# Take the uv binary from Astral's image (pinned to a minor version) rather than pip-installing it.
COPY --from=ghcr.io/astral-sh/uv:0.13 /uv /usr/local/bin/uv

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PYTHON_DOWNLOADS=never

# Dependencies first, in their own layer, so a code change doesn't reinstall them.
# --locked: fail if uv.lock is out of date with pyproject.toml.
COPY --chown=1001:0 pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-cache

COPY --chown=1001:0 app.py ./

ENV PATH="/opt/app-root/src/.venv/bin:$PATH"
EXPOSE 8080
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "--workers", "2", "app:app"]
