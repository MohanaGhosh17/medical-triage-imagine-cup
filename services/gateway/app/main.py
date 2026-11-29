from fastapi import FastAPI

app = FastAPI(
    title="OmniTriage Gateway",
    version="0.1.0",
    description="Starter API only; authentication and clinical workflows are not implemented.",
)


@app.get("/health", tags=["operations"])
def health() -> dict[str, str]:
    return {"status": "ok", "service": "gateway"}
