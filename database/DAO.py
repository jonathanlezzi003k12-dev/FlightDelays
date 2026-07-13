from database.DB_connect import DBConnect
from model.airport import Airport
from model.flight import Flight


class DAO():

    @staticmethod
    def getAirport():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select * from airports"""

        cursor.execute(query)#gli passo il numero

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result
    @staticmethod
    def getVertici(n):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select k.idAeroporto,k.IATA_CODE, count(*) as conta 
                from (select a.ID as idAeroporto,a.IATA_CODE ,f.AIRLINE_ID , count(*) as conta
                from airports a ,flights f 
                where a.ID =f.DESTINATION_AIRPORT_ID or a.ID =f.ORIGIN_AIRPORT_ID 
                group by a.ID ,a.IATA_CODE ,f.AIRLINE_ID ) k
                group by k.idAeroporto,k.IATA_CODE
                having conta>=%s
                order by conta asc """

        cursor.execute(query, (n,))#gli passo il numero

        for row in cursor:
            result.append((row["idAeroporto"],row["IATA_CODE"],row["conta"]))

        cursor.close()
        conn.close()
        return result
    @staticmethod
    def getArchiPesati(idMap):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """select f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID, count(*)as peso
                    from flights f 
                    group by f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID 
                    order by f.ORIGIN_AIRPORT_ID ,f.DESTINATION_AIRPORT_ID """
        cursor.execute(query)#

        for row in cursor:
            result.append(Flight(idMap[row["ORIGIN_AIRPORT_ID"]],
                          idMap[row["DESTINATION_AIRPORT_ID"]],
                                  row["peso"]))


        cursor.close()
        conn.close()
        return result
    @staticmethod
    def getVicini(vertice):
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """"""

        cursor.execute(query)#gli passo il numero

        for row in cursor:
            result.append((row["partenza"],row["arrivo"]))

        cursor.close()
        conn.close()
        return result





