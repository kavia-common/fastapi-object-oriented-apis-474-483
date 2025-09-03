"""
Base components for building object-oriented FastAPI routers.

Having each feature provide a concrete subclass of `BaseRouter`
allows us to keep route logic encapsulated and easy to maintain.
"""

from fastapi import APIRouter, FastAPI
from typing import List


class BaseRouter:
    """
    BaseRouter is a convenience wrapper that keeps together a FastAPI
    `APIRouter` instance and its url prefix.  Sub-classes should:

    1. Call `super().__init__(prefix="...")` in ``__init__``.
    2. Define their endpoint handlers (using `self.router.<method>`).

    The concrete router can then be *mounted* on a FastAPI app by simply
    calling `register(app)`.

    Example
    -------
    ```python
    class HelloRouter(BaseRouter):
        def __init__(self) -> None:
            super().__init__(prefix="/api/hello")

            # PUBLIC_INTERFACE
            @self.router.get("", summary="Say hello")
            def read_root() -> dict[str, str]:
                return {"message": "Hello World"}
    ```
    """

    # PUBLIC_INTERFACE
    def __init__(self, *, prefix: str, tags: List[str] | None = None) -> None:
        self.prefix = prefix
        self.tags = tags or []
        self.router: APIRouter = APIRouter(prefix=self.prefix, tags=self.tags)

    # PUBLIC_INTERFACE
    def register(self, app: FastAPI) -> None:
        """
        Include this router on the supplied FastAPI app.

        Parameters
        ----------
        app: FastAPI
            The application on which to mount the router.
        """
        app.include_router(self.router)
