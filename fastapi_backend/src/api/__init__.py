"""
Package initializer for `api`.

Exposes the FastAPI application instance as `app` so that ASGI servers
(Uvicorn, Hypercorn, etc.) can import it via:

    uvicorn api:app

This also allows external modules (e.g., tests) to easily import the
running application.
"""

# PUBLIC_INTERFACE
from .main import app  # noqa: F401
