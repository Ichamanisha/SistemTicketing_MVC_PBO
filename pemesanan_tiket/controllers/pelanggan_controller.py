# tambah pelanggan
# tampil pelanggan
# hapus pelanggan

from models.pelanggan import PelangganModel

class PelangganController:
    def __init__(self):
        self.model = PelangganModel()

    def tambah(self, data):
        self.model.insert(data)

    def tampil(self):
        return self.model.get_all()

    def update(self, kolom, nilai, id):
        self.model.update(kolom, nilai, id)

    def delete(self, id):
        self.model.delete(id)