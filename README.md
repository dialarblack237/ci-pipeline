# CI Pipeline

A small Python text-statistics app wrapped in a multi-job GitHub Actions pipeline: lint, test matrix, caching, Docker build and artifact upload.

[![CI](https://github.com/dialarblack237/ci-pipeline/actions/workflows/ci.yml/badge.svg)](https://github.com/dialarblack237/ci-pipeline/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.10--3.13-3776ab?logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-ready-2496ed?logo=docker&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

## Features

- Sample app `textstats`: word/sentence counts and top words, as a library and a JSON CLI
- Four-stage workflow: lint, test matrix, Docker build, artifacts
- pip caching, Docker layer caching (GitHub cache backend), concurrency cancellation, least-privilege permissions
- Coverage report and Docker image uploaded as artifacts

## Tech Stack

Python 3.10-3.13, pytest + pytest-cov, Ruff, Docker, GitHub Actions.

## Project Structure

```
src/textstats/        library and CLI
tests/                pytest suites
Dockerfile            slim, non-root image
requirements-dev.txt  pinned dev tools
.github/workflows/ci.yml
docs/architecture.md
```

## Quick Start

```bash
git clone https://github.com/dialarblack237/ci-pipeline.git
cd ci-pipeline
python -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
echo "One two. Two three!" | PYTHONPATH=src python -m textstats
docker build -t textstats . && echo "Hello hello world" | docker run --rm -i textstats
```

## Pipeline stages

| Job | What it does |
|---|---|
| `lint` | Installs pinned tools (pip cache keyed on `requirements-dev.txt`), runs `ruff check` and `ruff format --check`. Fast feedback first. |
| `test` | Runs after lint across a Python 3.10/3.11/3.12/3.13 matrix (`fail-fast: false` so every version reports). Runs pytest with coverage and uploads `coverage.xml` per version as an artifact. |
| `docker` | Runs after tests. Builds the image with Buildx using the GitHub Actions layer cache, smoke-tests it by piping text through the container, saves it as `textstats-image.tar.gz` and uploads it (7-day retention). |

Workflow-wide: `permissions: contents: read`, and a `concurrency` group cancels superseded runs on the same ref.

## Configuration

| Item | Where | Description |
|---|---|---|
| Python versions | `matrix.python-version` in `ci.yml` | Versions tested |
| Dev tool versions | `requirements-dev.txt` | Pinned pytest, pytest-cov, ruff |
| Env vars | `.env.example` | None required |

## Running tests

```bash
pytest --cov=textstats      # 10 tests
ruff check . && ruff format --check .
```

## Verification status

Tests and lint were run locally and the workflow passed `actionlint`. The workflow itself has not run on GitHub and the Docker image was not built here (no running Docker daemon), so the `docker` job is unverified.

## Roadmap

- Publish the image to GHCR on tags
- Add dependency caching metrics and a type-check job (mypy)
- Release workflow that builds and uploads a wheel

## Author

Alvares Arcel DIFFOUO - [github.com/dialarblack237](https://github.com/dialarblack237)

Licensed under the MIT License.
