from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# Import router classes
from .routers.endpoint1 import Endpoint1Router
from .routers.endpoint2 import Endpoint2Router
from .routers.endpoint3 import Endpoint3Router

app = FastAPI(
    title="FastAPI OO Example",
    description="Demonstration of object-oriented router organization with three endpoints.",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
Endpoint1Router().register(app)
Endpoint2Router().register(app)
Endpoint3Router().register(app)


@app.get("/", summary="Health Check", tags=["Utility"])
def health_check():
    """Health-check endpoint used for liveness probes."""
    return {"message": "Healthy"}
