import os
from db import get_connection, create_tables

create_tables()

def insert_images(folder, label):
    conn = get_connection()
    cur = conn.cursor()

    for file in os.listdir(folder):
        path = os.path.join(folder, file)
        cur.execute(
            "INSERT INTO images (path, label) VALUES (?, ?)",
            (path, label)
        )

    conn.commit()
    conn.close()

insert_images("images/pencil", "pencil")
insert_images("images/other", "other")
