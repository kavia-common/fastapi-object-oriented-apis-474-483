from typing import Dict

from ..core.base import BaseRouter


class Endpoint3Router(BaseRouter):
    """Router encapsulating `/api/endpoint3` endpoints."""

    # PUBLIC_INTERFACE
    def __init__(self) -> None:
        super().__init__(prefix="/api/endpoint3", tags=["Endpoints"])

        # PUBLIC_INTERFACE
        @self.router.get(
            "",
            summary="Endpoint 3",
            description="Returns a static response from endpoint 3",
            operation_id="endpoint3_get",
        )
        def get_endpoint3() -> Dict[str, str]:
            return {"endpoint": "endpoint3", "data": "Welcome from endpoint 3"}
