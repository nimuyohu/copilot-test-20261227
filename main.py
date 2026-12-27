from datetime import datetime, timezone

from fastapi import FastAPI

app = FastAPI()


@app.get("/datetime")
def get_datetime() -> dict[str, datetime]:
    return {"datetime": datetime.now(timezone.utc)}
