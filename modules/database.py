import sqlite3, os, json
from config import DB_PATH
def conn():
    os.makedirs(os.path.dirname(DB_PATH),exist_ok=True)
    c=sqlite3.connect(DB_PATH,check_same_thread=False)
    c.row_factory=sqlite3.Row
    return c
def init_db():
    with conn() as c:
        c.execute("""CREATE TABLE IF NOT EXISTS wardrobe(
        id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, category TEXT, color TEXT,
        pattern TEXT, season TEXT, gender TEXT, brand TEXT, notes TEXT, image_path TEXT,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
        c.execute("""CREATE TABLE IF NOT EXISTS outfits(
        id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT, occasion TEXT, aesthetic TEXT,
        item_ids TEXT, add_ons TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP)""")
def add_item(data):
    with conn() as c:
        cur=c.execute("""INSERT INTO wardrobe(name,category,color,pattern,season,gender,brand,notes,image_path)
        VALUES(?,?,?,?,?,?,?,?,?)""",tuple(data.get(k,"") for k in ["name","category","color","pattern","season","gender","brand","notes","image_path"]))
        return cur.lastrowid
def get_items():
    with conn() as c: return [dict(x) for x in c.execute("SELECT * FROM wardrobe ORDER BY created_at DESC")]
def delete_item(item_id):
    with conn() as c: c.execute("DELETE FROM wardrobe WHERE id=?",(item_id,))
def save_outfit(title,occasion,aesthetic,item_ids,add_ons):
    with conn() as c: c.execute("INSERT INTO outfits(title,occasion,aesthetic,item_ids,add_ons) VALUES(?,?,?,?,?)",
        (title,occasion,aesthetic,json.dumps(item_ids),json.dumps(add_ons)))
def get_outfits():
    with conn() as c: return [dict(x) for x in c.execute("SELECT * FROM outfits ORDER BY created_at DESC")]
def count_items(): return len(get_items())
def count_saved(): return len(get_outfits())
