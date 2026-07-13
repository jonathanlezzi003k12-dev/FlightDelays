import copy

import networkx as nx
from database.DAO import DAO


class Model:
    def __init__(self):
        #===========================
        #GRAFO
        self._graph=nx.Graph()
        #===========================
        #DIZIONARIO PER AEREOPORTI
        self._idMapAeroporto={}
        self._getAllAirport=DAO.getAirport()
        for n in self._getAllAirport:
            #quindi ho oggetti di tipo aereoporto salvati con struttura chiave valore
            self._idMapAeroporto[n.ID]=n
        #===========================
        #RICORSIONE




    #====================================================
    #COSTRUZIONE DEL GRAFO
    def loadgraph(self,N):
        self._graph.add_nodes_from(self._getNodi(N))
        self._getArchiPesatiVersione3()
    def _getNodi(self,N):
        #con N paramentro che devo passargli
        idAereoporti_IataCode_Conta=DAO.getVertici(N)
        nodiToTali=[]
        for  a in idAereoporti_IataCode_Conta :
            nodiToTali.append(self._idMapAeroporto[a[0]])
        #print (nodiToTali)
        return nodiToTali
    def _getArchiPesatiVersione3(self):
        #verifico se i nodi si trovano nel grafo
        tuttiArchi=DAO.getArchiPesati(self._idMapAeroporto)#mi restituisce oggetti di tipo Aeropoto
        for e in tuttiArchi:
            if e.ORIGIN_AIRPORT_ID in self._graph and e.DESTINATION_AIRPORT_ID in self._graph:
                if self._graph.has_edge(e.ORIGIN_AIRPORT_ID,e.DESTINATION_AIRPORT_ID):
                    self._graph[e.ORIGIN_AIRPORT_ID][e.DESTINATION_AIRPORT_ID]["weight"]+=e.peso
                else:
                    self._graph.add_edge(e.ORIGIN_AIRPORT_ID,e.DESTINATION_AIRPORT_ID,weight=e.peso)
    #====================================================
    #METODI CHE RESTITUISCONO I NODI E GLI ARCHI
    def returnNodi(self,):
        return list(self._graph.nodes())
    def returnArchiPesati(self,):
         return self._graph.edges(data=True)
    #====================================================
    #METODI VICINI
    def vicini(self,source):
        vicini=self._graph.neighbors(source)
        viciniTupla=[]
        for v in vicini:
            viciniTupla.append((v,self._graph[source][v]["weight"]))#tupla con vicino  e peso dell'arco che unisce il sorgente al vicino
        viciniTupla.sort(key=lambda x:x[1])#ordino per peso
        return viciniTupla

    #====================================================
    #====================================================
    #METODI RICORSIVI

    #metodo che mi dice se il cammino esiste altrimenti restituisce false
    def haspath(self,v0,v1):
        #ci calcoliamo la componente connessa; e poi verifichiamo se
        #il secondo vertice è presente nella componente connessa
        #la componente connessa di v0 sono raggiungibili da v0 attraverso qualsiasi percorso

        #componente connessa che contiene v0
        return v1 in nx.node_connected_component(self._graph,v0)

    def getPath(self,v0,v1):
        dictOfPredecessors=dict(nx.bfs_predecessors(self._graph,v0))#per ogni chiave che è un nodo mi dice qual'è il nodo
        #precedente nell'albero di visita
        path=[v1]
        #finche non sono arrivato a v0 continuo ad aggiungere predecessori
        while path[0]!= v0:
            path.insert(0,dictOfPredecessors[path[0]])

        path=nx.shortest_path(v0,v1)

















    #====================================================
    #====================================================

