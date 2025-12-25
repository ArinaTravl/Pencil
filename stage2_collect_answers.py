from db import get_connection

conn = get_connection()
cur = conn.cursor()

cur.execute("SELECT id, path FROM images WHERE label IS NULL")
rows = cur.fetchall()

for img_id, path in rows:
    answer = input(f"Is this a pencil? {path} (y/n): ")

    label = "pencil" if answer.lower() == "y" else "other"
    cur.execute(
        "UPDATE images SET label = ? WHERE id = ?",
        (label, img_id)
    )

conn.commit()
conn.close()
