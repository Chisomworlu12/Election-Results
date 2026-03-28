from fastapi import APIRouter
from database import get_connection

router = APIRouter(prefix="/api/lga", tags=["LGA"])

@router.get("/")
def get_lgas():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT uniqueid, lga_name FROM lga ORDER BY lga_name")
    lgas = cur.fetchall()
    cur.close()
    conn.close()
    return lgas

@router.get("/{lga_id}/results")
def get_lga_summed_results(lga_id: int):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT r.party_abbreviation, SUM(r.party_score) AS total_score
        FROM announced_pu_results r
        JOIN polling_unit pu ON pu.uniqueid = r.polling_unit_uniqueid
        WHERE pu.lga_id = %s
        GROUP BY r.party_abbreviation
        ORDER BY total_score DESC
    """, (lga_id,))
    results = cur.fetchall()
    cur.close()
    conn.close()
    return {"lga_id": lga_id, "results": results}