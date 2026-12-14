import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._artists_list = []
        self.load_all_artists()
        self.connections = []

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
                self._graph.add_edge(conn[0], conn[1])

