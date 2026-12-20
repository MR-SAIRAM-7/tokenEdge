"""Vercel entry point. Keep writable files outside the read-only deployment."""

import os
from tempfile import gettempdir

os.environ.setdefault("TOKENEDGE_DATA_DIR", f"{gettempdir()}/tokenedge-cache")
os.environ.setdefault("TOKENEDGE_DB_URL", f"sqlite:///{gettempdir()}/tokenedge.db")
os.environ.setdefault("XDG_CACHE_HOME", gettempdir())
os.environ.setdefault("OMP_NUM_THREADS", "1")
if sha := os.getenv("VERCEL_GIT_COMMIT_SHA"):
    os.environ.setdefault("TOKENEDGE_GIT_SHA", sha[:7])

from tokenedge.api.main import app  # noqa: E402

__all__ = ["app"]
