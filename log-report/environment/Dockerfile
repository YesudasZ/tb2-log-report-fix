# Approved base pinned by digest (python:3.11-slim, multi-arch manifest list).
FROM python:3.11-slim@sha256:baf89808ec37adeaab83cec287adb4a2afa4a11c1d51e961c7ec737877e61af6

RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input ships in the agent image. solution_hint.py (the leaked
# reference solution) has been removed from the build context entirely.
COPY access.log /app/access.log
