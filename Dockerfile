FROM apache/superset:5.0.0

USER root

# install pip into superset venv
RUN /app/.venv/bin/python -m ensurepip --upgrade

# now install oauth dependency
RUN /app/.venv/bin/python -m pip install --no-cache-dir authlib

USER superset
