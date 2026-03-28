from fastapi import APIRouter, HTTPException
from database import get_connection

router = APIRouter(prefix="/api/polling-units", tags=["Polling Units"])

@router.get("/")
def get_polling_units():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT uniqueid, polling_unit_name FROM polling_unit ORDER BY polling_unit_name")
    units = cur.fetchall()
    cur.close()
    conn.close()
    return units

@router.get("/{uniqueid}/results")
def get_polling_unit_results(uniqueid: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT * FROM polling_unit WHERE uniqueid = %s", (uniqueid,))
    unit = cur.fetchone()
    if not unit:
        raise HTTPException(status_code=404, detail="Polling unit not found")
    cur.execute(
        "SELECT party_abbreviation, party_score FROM announced_pu_results WHERE polling_unit_uniqueid = %s",
        (uniqueid,)
    )
    results = cur.fetchall()
    cur.close()
    conn.close()
    return {"polling_unit": unit, "results": results}