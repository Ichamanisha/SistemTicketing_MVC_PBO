# panel sukses, warning, error
# helper prompt visual

from rich.console import Console
from rich.table import Table

console = Console()

def menu_utama():
    console.rule("[bold green]SISTEM PEMESANAN TIKET KONSER[/bold green]")
    console.print("""
1. Kelola Konser
2. Kelola Pelanggan
3. Kelola Pesanan
4. Keluar
""")
    return input("Pilih menu: ")

def tampil_table(headers, rows):
    table = Table(show_lines=True)
    for h in headers:
        table.add_column(h, justify="center")
    for r in rows:
        table.add_row(*(str(x) for x in r))
    console.print(table)