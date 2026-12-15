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
            self._view.create_alert("valore inserito non valido, deve essere un intero")
            return
        if min <= 0:
            print("valore non valido")
            self._view.create_alert("valore inserito non valido, deve essere un intero")
            return
        self._model.build_graph(min)
        print("Graph successfully created")

        self._view.ddArtist.disabled = False
        self.popola_ddArtists()
        self._view.btnArtistsConnected.disabled = False
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {self._model.n_nodes()} nodi (artisti), {self._model.n_edges()} archi"))
        self._view.update_page()

    def popola_ddArtists(self):
        for el in self._model.artist_list:
            self._view.ddArtist.options.append(ft.DropdownOption(key=el.id, text=el.name))

    def handle_connected_artists(self, e):
        self._view.txtMaxArtists.disabled = False
        self._view.txtMinDuration.disabled = False
        self._view.btnSearchArtists.disabled = False
        start = self._view.ddArtist.value #Restituisce la chiave dell'oggetto selezionato oppure None se nessun oggetto è selezionato
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato: {self._model.n_nodes()} nodi (artisti), {self._model.n_edges()} archi"))
        for art in self._model.get_connected_nodes(start):
            self._view.txt_result.controls.append(
                ft.Text(f"{art["obj"]} - numero di generi in comune: {art['weight']}"))
        self._view.update_page()

    def handle_search_artists(self, e):
        try:
            durata_min_min = self._view.txtMinDuration.value.split(":")
            durata_min_min = [int(durata_min_min[0]), int(durata_min_min[1])]
        except ValueError:
            self._view.create_alert("valore inserito non valido, il numero di minuti e secondi deve essere un intero")
            return
        except IndexError:
            self._view.create_alert("valore inserito non valido, inserire [minuti] : [secondi] con i : in mezzo")
            return
        for el in durata_min_min:
            if el < 0 or el >= 60:
                self._view.create_alert("valore inserito non valido")
                return
        durata_min_ms = ((durata_min_min[0]*60)+durata_min_min[1])*1000 #durata in ms
        max_n_artisti = len(self._view.ddArtist.options)
        try:
            max_artisti = self._view.txtMaxArtists.value
            if max_artisti == " ": max_artisti = max_n_artisti #Se l'utente non inserisce niente allora è il massimo
            max_artisti = int(max_artisti)
        except ValueError:
            self._view.create_alert("valore inserito non valido")
            return
        if max_artisti <= 0 or max_artisti > max_n_artisti:
            self._view.create_alert("valore inserito non valido")
            return
        start = self._view.ddArtist.value
        self._model.find_best_track(max_artisti, durata_min_ms, start)
        percorso = self._model.track
        peso_max = self._model.track_weight
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Cammino di peso massimo dell'artista {self._model.indice[int(start)]}"))
        self._view.txt_result.controls.append(ft.Text(f"Lunghezza {max_artisti}"))
        for el in percorso:
            self._view.txt_result.controls.append(ft.Text(el))
        self._view.txt_result.controls.append(ft.Text(f"Peso massimo {peso_max}"))
        self._view.update_page()