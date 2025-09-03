from typing import Dict

from ..core.base import BaseRouter


class Endpoint2Router(BaseRouter):
    """Router encapsulating `/api/endpoint2` endpoints."""

    # PUBLIC_INTERFACE
    def __init__(self) -> None:
        super().__init__(prefix="/api/endpoint2", tags=["Endpoints"])

        # PUBLIC_INTERFACE
        @self.router.get(
            "",
            summary="Endpoint 2",
            description="Returns a static response from endpoint 2",
            operation_id="endpoint2_get",
        )
        def get_endpoint2() -> Dict[str, str]:
            return {"endpoint": "endpoint2", "data": "Greetings from endpoint 2"}
