import sqlite3, traceback
from datetime import datetime
from pathlib import Path

WORK = Path(__file__).resolve().parent / "workspace_demo"

def journaliser_erreur(resume: str, resolution: str = "A analyser"):
    conn = sqlite3.connect(WORK / "erreurs.db")
    conn.execute(
        "INSERT INTO erreurs (date, resume, resolution) VALUES (?, ?, ?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M:%S"), resume, resolution)
    )
    conn.commit()
    conn.close()

def executer_lot():
    try:
        # Zone d'execution unique generee par le LLM (arborescence, CSV, SQL, Python)
        print("[OK] Execution du lot Alexandrie terminee sans erreur.")
    except Exception as exc:
        journaliser_erreur(f"{type(exc).__name__}: {exc}", traceback.format_exc(limit=1))
        print(f"[ERREUR] Incident journalise dans erreurs.db : {exc}")

if __name__ == "__main__":
    executer_lot()
