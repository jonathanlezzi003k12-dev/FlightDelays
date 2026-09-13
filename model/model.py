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
        self._bestCammino=[]
        self._bestScore=0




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
        return path

    #ricorsione
    def getCamminoOttimo(self,v0,v1,t):
        self._bestCammino=[]
        self._bestScore=0
        parziale=[v0]
        self._ricorsione(parziale,v1,t)


    def _ricorsione(self,parziale,v1,t):#devo avere una condizione di ottimalità e di terminazione separate
        #-verifico se parziale è una soluzione valida e in caso la salvo
        #PARZIALE è UNA SOLUZIONE SE L'ULTIMO ELEMENT E IL VERTICE IN CUI IO DEVO ANDARE
        if parziale[-1]==v1:#potenzialmente è una soluzione accettabile
            if self._getScore(parziale)>self._bestScore:
                #se entrambi le soluzioni sono vere me le salvo
                self._bestCammino=copy.deepcopy(parziale)
                self._bestScore=self._getScore(parziale)

        #-verifico se ha senso continuare ad aggiungere elemnti in parziale
        if len(parziale)==t+1: #allora parziale ha già raggiunto il numero massimo di tratte
            return
        #se l'if è falso allora posso aggiungere un altro nodo
        #-se non sono uscito espando parziale e faccio riorsione di nuovo con bcktracking
        for n in self._graph.neighbors(parziale[-1]):
            #assicuriamoci di non ripassare due volte nello stesso nodo
            if n not in parziale:
                #se il mio nodo non è in parziale allora lo posso aggiungere
                parziale.append(n)
                self._ricorsione(parziale, v1,t)
                parziale.pop()

    def _getScore(self,parziale):
        #deve sommare il peso negli archi
        sumPesi=0
        for i in range(0,len(parziale)-1):
            sumPesi+=self._graph[i][i+1]["weight"]
            return sumPesi















    #====================================================
    #====================================================

