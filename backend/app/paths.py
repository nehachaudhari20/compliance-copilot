"""Default file locations, resolved from the repository root.

Defaults no longer depend on the directory the server or CLI is started from.
Environment variables still override them; relative values given there are
used as written (relative to the current directory).

On Vercel the deployment filesystem is read-only except `/tmp`, so corpus and
index paths default there unless overridden.
"""
import os
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FRONTEND_INDEX = REPO_ROOT / 'frontend' / 'index.html'
# The client-facing app, built from frontend/app with `npm run build`.
APP_INDEX = REPO_ROOT / 'frontend' / 'app' / 'dist' / 'index.html'
DEFAULT_REGISTRY = REPO_ROOT / 'datasets' / 'official_sources.json'
DEFAULT_INGESTION_REPORT = REPO_ROOT / 'data' / 'ingestion-report.json'


def on_vercel() -> bool:
    return bool(os.getenv('VERCEL') or os.getenv('VERCEL_ENV'))


def runtime_data_root() -> Path:
    if on_vercel():
        return Path(os.getenv('COPILOT_DATA_DIR') or '/tmp/compliance-copilot')
    return REPO_ROOT / 'data'


def setting_path(variable, default):
    value = os.getenv(variable)
    if value:
        return Path(value)
    if on_vercel():
        return runtime_data_root() / Path(default).name
    return REPO_ROOT / default


def corpus_path():
    value = os.getenv('COPILOT_DB')
    if value:
        return Path(value)
    if on_vercel():
        return runtime_data_root() / 'corpus.sqlite3'
    return REPO_ROOT / 'data/corpus.sqlite3'


def chroma_path():
    value = os.getenv('CHROMA_PATH')
    if value:
        return Path(value)
    if on_vercel():
        return runtime_data_root() / 'chroma'
    return REPO_ROOT / 'data/chroma'


def model_path():
    return setting_path('EMBEDDING_MODEL_PATH', 'data/models/bge-m3')
