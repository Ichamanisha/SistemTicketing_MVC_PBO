# class Konser
# struktur objek
# hanya data

from models.database import get_connection

class KonserModel:
    def insert(self, data):
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO konser VALUES (?, ?, ?, ?, ?, ?)", data)
        con.commit()

    def get_all(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT * FROM konser")
        return cur.fetchall()

    def update(self, kolom, nilai, id_konser):
        con = get_connection()
        cur = con.cursor()
        cur.execute(f"UPDATE konser SET {kolom}=? WHERE id_konser=?", (nilai, id_konser))
        con.commit()

    def delete(self, id_konser):
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM konser WHERE id_konser=?", (id_konser,))
        con.commit()