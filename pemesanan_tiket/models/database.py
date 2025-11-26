# handle koneksi sqlite
# create table
# init db

import sqlite3

DB_NAME = "pemesanan_tiket.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def setup_database():
    with get_connection() as con:
        cur = con.cursor()

        cur.execute("""
        CREATE TABLE IF NOT EXISTS konser (
            id_konser TEXT PRIMARY KEY,
            nama_acara TEXT,
            tanggal TEXT,
            lokasi TEXT,
            kuota_reguler INTEGER,
            kuota_vip INTEGER
        )
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS pelanggan (
            id_pelanggan TEXT PRIMARY KEY,
            nama TEXT,
            email TEXT
        )
        """)

        cur.execute("""
        CREATE TABLE IF NOT EXISTS pesanan (
            id_transaksi INTEGER PRIMARY KEY AUTOINCREMENT,
            id_pelanggan TEXT,
            id_konser TEXT,
            jenis_tiket TEXT,
            harga INTEGER,
            FOREIGN KEY(id_pelanggan) REFERENCES pelanggan(id_pelanggan),
            FOREIGN KEY(id_konser) REFERENCES konser(id_konser)
        )
        """)

setup_database()