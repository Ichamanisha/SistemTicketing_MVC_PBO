# menu utama
# loop input user
# routing ke controller
# tanpa DB query dan UI detail

from controllers.konser_controller import KonserController
from controllers.pelanggan_controller import PelangganController
from controllers.pesanan_controller import PesananController

from views.view_konser import menu_konser, tambah as tambah_konser, update as update_konser
from views.view_pelanggan import menu_pelanggan, tambah as tambah_pelanggan, update as update_pelanggan
from views.view_general import menu_utama, tampil_table
from views.view_pesanan import *

from rich.console import Console

console = Console()

def main():
    kc = KonserController()
    pc = PelangganController()
    ps = PesananController()

    while True:
        pilih = menu_utama()

        # KONSER
        if pilih == "1":
            while True:
                sub = menu_konser()
                if sub == "1":
                    kc.tambah(tambah_konser())  # <-- BUKAN tambah()
                elif sub == "2":
                    tampil_table(["ID","Nama","Tanggal","Lokasi","Reg","VIP"], kc.tampil())
                elif sub == "3":
                    kc.update(*update_konser())
                elif sub == "4":
                    kc.delete(Prompt.ask("ID Konser"))
                else:
                    console.print("[red]Pilihan tidak valid![/red]")

        # PELANGGAN
        elif pilih == "2":
            while True:
                sub = menu_pelanggan()
                if sub == "1":
                    pc.tambah(tambah_pelanggan())
                elif sub == "2":
                    tampil_table(["ID","Nama","Email"], pc.tampil())
                elif sub == "3":
                    pc.update(*update_pelanggan())
                elif sub == "4":
                    pc.delete(Prompt.ask("ID Pelanggan"))
                else:
                    console.print("[red]Pilihan tidak valid![/red]")

        # PESANAN
        elif pilih == "3":
            while True:
                sub = menu_pesanan()
                if sub == "1":
                    info = ps.pesan(*input_order())
                    console.print(f"[green]Tiket Dipesan[/green]\n{info}")
                elif sub == "2":
                    tampil_table(["ID","Nama","Konser","Tiket","Harga"], ps.tampil())
                elif sub == "3":
                    ps.delete(Prompt.ask("ID Pesanan"))
                else:
                    console.print("[red]Pilihan tidak valid![/red]")

        # KELUAR SISTEM
        elif pilih == "4":
            console.print("[bold red]Keluar dari sistem...[/bold red]")
            break
        else:
            console.print("[red]Pilihan tidak valid![/red]")

main()

console.rule("[bold green]SELESAI[/bold green]")