from typing import Dict

from ..core.base import BaseRouter


class Endpoint1Router(BaseRouter):
    """Router encapsulating `/api/endpoint1` endpoints."""

    # PUBLIC_INTERFACE
    def __init__(self) -> None:
        super().__init__(prefix="/api/endpoint1", tags=["Endpoints"])

        # Define endpoints
        # PUBLIC_INTERFACE
        @self.router.get(
            "",
            summary="Endpoint 1",
            description="Returns a static response from endpoint 1",
            operation_id="endpoint1_get",
        )
        def get_endpoint1() -> Dict[str, str]:
            return {"endpoint": "endpoint1", "data": "Hello from endpoint 1"}
