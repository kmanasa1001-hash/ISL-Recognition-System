import sqlite3, os
DB_PATH=os.getenv("HISTORY_DB","isl_history.db")
def init_db():
    with sqlite3.connect(DB_PATH) as con:
        con.execute("""CREATE TABLE IF NOT EXISTS predictions(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            label TEXT, confidence REAL, source TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
def save_prediction(label, confidence, source):
    with sqlite3.connect(DB_PATH) as con:
        con.execute("INSERT INTO predictions(label,confidence,source) VALUES(?,?,?)",
                    (label, confidence, source))
def get_history(limit=50):
    with sqlite3.connect(DB_PATH) as con:
        rows=con.execute("SELECT id,label,confidence,source,created_at FROM predictions ORDER BY id DESC LIMIT ?",
                         (limit,)).fetchall()
    return [{"id":r[0],"label":r[1],"confidence":r[2],"source":r[3],"created_at":r[4]} for r in rows]
