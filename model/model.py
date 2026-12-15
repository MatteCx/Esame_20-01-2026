import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self.load_all_artists()
        self.connections = []
        self.indice = {}
        self.track = []
        self.track_weight = 0
        self.max_n_artists = 0

    def load_all_artists(self):
        self._artists_list = DAO.get_all_artists()

    def load_artists_with_min_albums(self, min_albums):
        self._artists_list = DAO.get_artists_with_min_albums(min_albums)

    def load_connections(self):
        self.connections = DAO.get_edges()

    def build_graph(self, min_albums):
        self._graph.clear()
        self.load_artists_with_min_albums(min_albums)
        for artist in self._artists_list:
            self._graph.add_node(artist)
        self.load_connections()
        for conn in self.connections:
            if conn[0] in self._artists_list and conn[1] in self._artists_list:
                self._graph.add_edge(conn[0], conn[1], weight=self.connections[conn])
        '''
        for edge in self._graph.edges():
            print(f"edge: {edge}, weight: {self._graph[edge[0]][edge[1]]['weight']}")
        '''
        self.genera_indice()




    def n_nodes(self):
        return self._graph.number_of_nodes()

    def n_edges(self):
        return self._graph.number_of_edges()

    def get_connected_nodes(self, start):
        result = []
        start = self.indice[int(start)]
        punti_vicini = sorted(self._graph.neighbors(start))
        for el in punti_vicini:
            result.append({"obj":el, 'weight':self._graph[start][el]['weight']})
        return result

    def genera_indice(self):
        for el in self._graph.nodes():
            self.indice[el.id] = el

    def find_best_track(self, max_n_artists, durata_min, sp):
        starting_point = self.indice[int(sp)]
        self.max_n_artists = max_n_artists
        artisti_validi = DAO.find_valid_artists(durata_min) #esegue la query sql per prendere tutti gli artisti che hanno
        artisti_nodes_id = [int(value.id) for value in self._graph.nodes()] #crea un set con gli id degli artisti che fanno parte del grafo (nodi)
        artisti_validi = set(artisti_nodes_id).intersection(artisti_validi) #degli artisti che fanno parte del grafo, prende solo quello validi
        artisti_validi.discard(int(sp))
        self.recursion(starting_point, [starting_point], 0, artisti_validi)

    def recursion(self, point, ps, pw, va):
        if len(ps) == self.max_n_artists:
            if pw > self.track_weight:
                self.track_weight = pw
                self.track = [el for el in ps]
                return

        for artist in self._graph.neighbors(point):
            if artist.id in va:
                peso = self._graph[point][artist]['weight']
                ps.append(artist)
                va.discard(artist.id)
                self.recursion(artist, ps, pw + peso, va)
                va.add(artist.id)
                ps.remove(artist)
                #Preferisco fare il backtracking piuttosto che inserire i dati puliti dentro la funzione recursion
                #perché se faccio dentro la funzione deve creare + liste e + set che mi rimangono in memoria in oltre
                #la creazione di un nuovo set e di una nuova lista ha un costo computazionale maggiore di aggiungere e
                #rimuovere un elemento.

    @property
    def artist_list(self):
        return self._artists_list
