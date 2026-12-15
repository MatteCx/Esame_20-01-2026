from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        print(conn)
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artists_with_min_albums(min_albums):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                    select ar.id as id, ar.name as name
                    from artist ar inner join album al on(al.artist_id = ar.id)
                    group by ar.id
                    having count(distinct al.id) >= %s
                    """
        cursor.execute(query, (min_albums, ))
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_edges():
        conn = DBConnect.get_connection()
        result = set()
        cursor = conn.cursor(dictionary=True)
        query = """
                    with base as (select ar.id as id, ar.name as name, t.genre_id as genre_id
                                    from artist ar, album al, track t 
                                    where ar.id = al.artist_id and al.id = t.album_id
                                    group by ar.id, ar.name, t.genre_id 
                                    order by ar.id)
                    select b1.id as id1, b1.name as name1, b2.id as id2, b2.name as name2, count(*) as weight
                    from base b1 inner join base b2
                    where b1.id <> b2.id and b1.genre_id = b2.genre_id
                    group by b1.id, b1.name, b2.id, b2.name
                    """
        #La prima parte (quella nel with) seleziona una tabella contenente ogni id, nome dell'artista e genere
        #La seconda parte chiede che l'artista sia diverso ma il genere uguale
        cursor.execute(query)
        result = {}
        for row in cursor.fetchall():
            artist1 = Artist(id=row['id1'], name=row['name1'])
            artist2 = Artist(id=row['id2'], name=row['name2'])
            T = tuple(sorted([artist1, artist2]))
            if T not in result:
                result[T] = row['weight']
        #Questo sistema fa si che la coppia (artista2,artista1) non venga sovrascritta se (artista1,artista2) è già presente
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def find_valid_artists(tracks):
        conn = DBConnect.get_connection()
        cursor = conn.cursor()
        query = """
                SELECT distinct(a.artist_id) as id
                FROM album a inner join track t on(t.album_id = a.id)
                WHERE t.milliseconds >= 450000
                """
        cursor.execute(query)
        result = set([el[0] for el in cursor.fetchall()])
        cursor.close()
        conn.close()
        return result