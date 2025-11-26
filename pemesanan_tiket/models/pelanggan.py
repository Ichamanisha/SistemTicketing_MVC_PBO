# class pelanggan

from models.database import get_connection

class PelangganModel:
    def insert(self, data):
        con = get_connection()
        cur = con.cursor()
        cur.execute("INSERT INTO pelanggan VALUES (?, ?, ?)", data)
        con.commit()

    def get_all(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("SELECT * FROM pelanggan")
        return cur.fetchall()

    def update(self, kolom, nilai, id_p):
        con = get_connection()
        cur = con.cursor()
        cur.execute(f"UPDATE pelanggan SET {kolom}=? WHERE id_pelanggan=?", (nilai, id_p))
        con.commit()

    def delete(self, id_p):
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM pelanggan WHERE id_pelanggan=?", (id_p,))
        con.commit()