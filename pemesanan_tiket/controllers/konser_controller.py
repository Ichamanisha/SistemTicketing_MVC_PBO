# tambah konser
# tampil konser
# hapus konser
# update kalau nanti ditambah

from models.konser import KonserModel

class KonserController:
    def __init__(self):
        self.model = KonserModel()

    def tambah(self, data):
        self.model.insert(data)

    def tampil(self):
        return self.model.get_all()

    def update(self, kolom, nilai, id):
        self.model.update(kolom, nilai, id)

    def delete(self, id):
        self.model.delete(id)