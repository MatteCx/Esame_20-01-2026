import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        try:
            min = int(self._view.txtNumAlbumMin.value)
        except ValueError:
            print("valore non valido")
            self._view.create_alert("valore inserito NON valido, deve essere un intero")
            return
        self._model.build_graph(min)
        print("Graph succesfully created")

    def handle_connected_artists(self, e):
        pass


