from datetime import date, datetime, timedelta, timezone

from fastapi import FastAPI

app = FastAPI()


@app.get("/datetime")
def get_datetime() -> dict[str, datetime]:
    return {"datetime": datetime.now(timezone.utc)}


@app.get("/tomorrow")
def get_tomorrow() -> dict[str, date]:
    tomorrow = datetime.now(timezone.utc).date() + timedelta(days=1)
    return {"date": tomorrow}
