# tabel daftar konser

from rich.console import Console
from rich.prompt import Prompt

console = Console()

def menu_konser():
    console.rule("[bold green]MENU KONSER[/bold green]")
    console.print("""
1. Tambah Konser
2. Tampil Konser
3. Update Konser
4. Hapus Konser
5. Kembali
""")
    return Prompt.ask("Pilih opsi konser")

def tambah():
    id_k = Prompt.ask("ID Konser")
    nama = Prompt.ask("Nama Acara")
    tanggal = Prompt.ask("Tanggal (YYYY-MM-DD)")
    lokasi = Prompt.ask("Lokasi")
    reg = int(Prompt.ask("Kuota Reguler"))
    vip = int(Prompt.ask("Kuota VIP"))
    return (id_k, nama, tanggal, lokasi, reg, vip)

def update():
    id_k = Prompt.ask("Masukkan ID konser")
    kolom = Prompt.ask("Kolom (nama_acara/tanggal/lokasi/kuota_reguler/kuota_vip)")
    nilai = Prompt.ask("Nilai baru")
    return kolom, nilai, id_k