from fastapi import FastAPI

app = FastAPI(title="Mender API")


@app.get("/api")
def welcome() -> dict[str, str]:
    return {"message": "Welcome to the Mender API."}
