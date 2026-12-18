FROM astral/uv:0.13.14-python3.13-trixie-slim@sha256:46bc0916a30aded96609f43290be9dd00e74ebc6e9a6cb70adc021205b17641a

RUN mkdir -p /app/

# Install dependencies
ENV UV_LINK_MODE=copy
ENV UV_PROJECT_ENVIRONMENT=/venv/
ENV VIRTUAL_ENV=/venv/
RUN --mount=type=cache,target=/root/.cache/uv \
    --mount=type=bind,from=root,source=uv.lock,target=/app/uv.lock \
    --mount=type=bind,from=root,source=pyproject.toml,target=/app/pyproject.toml \
    cd /app/ && \
    uv sync --locked --no-install-project --compile-bytecode --group openapi_conversion

# Ensure UV don't check dependencies or lock file, since we installed everything before
ENV UV_FROZEN=1

# Ensure the cache folder is present and writable by anyone
# (Some commands run with limited privileges)
RUN mkdir -p /.cache/uv/ && chmod 777 /.cache/uv/
# Also fix the root folder where Python is downloaded
RUN find /root/ -type d -exec chmod a+rx {} +

ADD . /app
WORKDIR /app

ENTRYPOINT ["uv","run", "convert_openapi_to_implicitdict.py"]
