import sqlite3
from pathlib import Path

WORK = Path(__file__).resolve().parent / "workspace_demo"
WORK.mkdir(exist_ok=True)

(WORK / "Cadrage.txt").write_text("REGLES : Code modulaire, SQLite local, journalisation des erreurs.\n", encoding="utf-8")
(WORK / "Save.txt").write_text("ETAT : Initialisation du projet terminee. Prochaine etape : module metier.\n", encoding="utf-8")

for db_name, sql in [
    ("registre.db", "CREATE TABLE IF NOT EXISTS projets (nom TEXT PRIMARY KEY, statut TEXT, maj TEXT);"),
    ("erreurs.db", "CREATE TABLE IF NOT EXISTS erreurs (id INTEGER PRIMARY KEY AUTOINCREMENT, date TEXT, resume TEXT, resolution TEXT);")
]:
    conn = sqlite3.connect(WORK / db_name)
    conn.execute(sql)
    conn.commit()
    conn.close()

print(f"[OK] Gabarit Alexandrie initialise dans : {WORK}")
