# class parent Tiket
# subclass TiketReguler, TiketVIP

class Tiket:
    def __init__(self, id_tiket, harga, deskripsi="Tiket Umum"):
        self._id = id_tiket
        self._harga = harga
        self.deskripsi = deskripsi

    def get_harga(self):
        return self._harga

    def tampilkan(self):
        return f"ID: {self._id}, Harga Rp{self._harga:,}, {self.deskripsi}"

class TiketReguler(Tiket):
    def __init__(self, id):
        super().__init__(id, 500000, "REGULER")
    def tampilkan(self):
        return super().tampilkan() + " | Akses: Normal"

class TiketVIP(Tiket):
    def __init__(self, id):
        super().__init__(id, 1800000, "VIP")
        self.fasilitas = "Lounge & Fastlane"
    def tampilkan(self):
        return super().tampilkan() + f" | Fasilitas: {self.fasilitas}"