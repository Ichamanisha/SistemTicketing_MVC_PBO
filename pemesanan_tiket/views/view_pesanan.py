# tabel daftar pesanan

from rich.console import Console
from rich.prompt import Prompt

console = Console()

def menu_pesanan():
    console.rule("[bold green]MENU PESANAN[/bold green]")
    console.print("""
1. Pesan Tiket
2. Tampil Pesanan
3. Hapus Pesanan
4. Kembali
""")
    return Prompt.ask("Pilih opsi pesanan")

def input_order():
    id_p = Prompt.ask("ID Pelanggan")
    id_k = Prompt.ask("ID Konser")
    jenis = Prompt.ask("Jenis Tiket (REGULER/VIP)").upper()
    return id_p, id_k, jenis