# pesan tiket
# generate objek tiket
# insert ke db
# tampil list pesanan

from models.database import get_connection
from models.tiket import TiketReguler, TiketVIP

class PesananController:
    def pesan(self, id_p, id_k, jenis):
        if jenis == "REGULER":
            tiket = TiketReguler(0)
        else:
            tiket = TiketVIP(0)

        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            INSERT INTO pesanan(id_pelanggan, id_konser, jenis_tiket, harga)
            VALUES (?, ?, ?, ?)
        """, (id_p, id_k, jenis, tiket.get_harga()))
        con.commit()

        return tiket.tampilkan()

    def tampil(self):
        con = get_connection()
        cur = con.cursor()
        cur.execute("""
            SELECT id_transaksi, nama, nama_acara, jenis_tiket, harga
            FROM pesanan
            JOIN pelanggan USING(id_pelanggan)
            JOIN konser USING(id_konser)
        """)
        return cur.fetchall()

    def delete(self, id):
        con = get_connection()
        cur = con.cursor()
        cur.execute("DELETE FROM pesanan WHERE id_transaksi=?", (id,))
        con.commit()