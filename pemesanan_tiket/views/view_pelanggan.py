# tabel daftar pelanggan

from rich.console import Console
from rich.prompt import Prompt

console = Console()

def menu_pelanggan():
    console.rule("[bold green]MENU PELANGGAN[/bold green]")
    console.print("""
1. Tambah Pelanggan
2. Tampil Pelanggan
3. Update Pelanggan
4. Hapus Pelanggan
5. Kembali
""")
    return Prompt.ask("Pilih opsi pelanggan")

def tambah():
    id_p = Prompt.ask("ID Pelanggan")
    nama = Prompt.ask("Nama Pelanggan")
    email = Prompt.ask("Email")
    return (id_p, nama, email)

def update():
    id_p = Prompt.ask("Masukkan ID pelanggan")
    kolom = Prompt.ask("Kolom (nama/email)")
    nilai = Prompt.ask("Nilai baru")
    return kolom, nilai, id_p