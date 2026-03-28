from fastapi import APIRouter, HTTPException
from database import get_connection
from pydantic import BaseModel
from typing import List

router = APIRouter(prefix="/api/results", tags=["Results"])

class PartyResult(BaseModel):
    party_abbreviation: str
    party_score: int

class NewPollingUnitResult(BaseModel):
    polling_unit_uniqueid: int
    entered_by_user: str
    results: List[PartyResult]

@router.post("/store")
def store_results(payload: NewPollingUnitResult):
    conn = get_connection()
    cur = conn.cursor()
    try:
        for party in payload.results:
            cur.execute("""
                INSERT INTO announced_pu_results 
                    (polling_unit_uniqueid, party_abbreviation, party_score, entered_by_user, date_entered)
                VALUES (%s, %s, %s, %s, NOW())
            """, (
                payload.polling_unit_uniqueid,
                party.party_abbreviation,
                party.party_score,
                payload.entered_by_user
            ))
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        cur.close()
        conn.close()
    return {"message": "Results stored successfully"}