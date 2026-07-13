import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model
        self._choicePartenza=None
        self._choiceArrivo=None
        self._nMaxTratte=None


    #per prendere 21
    #===========================================
    #===========================================
    #CARICA GRAFO CONTROLLER
    def creaGrafo(self,e):
        Ncompagnie=self._view._txtCompAeree.value


        if Ncompagnie == "":
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("inserisci un numero di compagnie", color="red"))
            self._view.update_page()
        try:
            Nc=int(Ncompagnie)
        except ValueError:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Attenzione inserire un valore numerico", color="red"))
            self._view.update_page()
            return
        #carico il grafo
        self._model.loadgraph(Nc)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("grafo caricato", color="green"))
        self.loadDDPartenze()
        self._view.dd_apart.disabled=False
        self._view.dd_adest.disabled=False
        self._view.update_page()
    #===========================================
    #RIEMPIO IL MIO DROP DOWN
    def loadDDPartenze(self):
        aeroporti=self._model.returnNodi()
        for a in aeroporti:
            self._view.dd_apart.options.append(ft.dropdown.Option(text=a.AIRPORT,#se voglio l'oggetto del drop down utilizzo control.data se voglio il testo utilizzo value
                                                                  data=a,
                                                                  on_click=self.choiceDDAeroportoP))
            self._view.dd_adest.options.append(ft.dropdown.Option(text=a.AIRPORT,#se voglio l'oggetto del drop down utilizzo control.data se voglio il testo utilizzo value
                                                                  data=a,
                                                                  on_click=self.choiceDDAeroportoA))
    def choiceDDAeroportoP(self,e):
        self._choicePartenza=e.control.data
        print(f"hai selezionato l'aeroporto di partenza {self._choicePartenza}")
    def choiceDDAeroportoA(self,e):
        self._choiceArrivo=e.control.data
        print(f"hai selezionato l'aeroporto di arrivo {self._choiceArrivo}")
    def calcolaVicini(self,e):
        if self._choicePartenza is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("non ci sono vicini", color="red"))
            self._view.update_page()
        else:
            vicini=self._model.vicini(self._choicePartenza)#lista di tuple
            self._view.txt_result.controls.clear()
            for v in vicini:
                self._view.txt_result.controls.append(ft.Text(f"vicino{v[0]} e peso :{v[1]}", color="green"))
            self._view.update_page()
    #===========================================
    #===========================================






    #PER PRENDERE 30
    #===========================================
    #===========================================
    def  TestConnessione(self,e):


        pass



    #===========================================
    #===========================================
