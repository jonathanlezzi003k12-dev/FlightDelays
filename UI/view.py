import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Template application using MVC and DAO"
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.LIGHT
        # controller (it is not initialized. Must be initialized in the main, after the controller is created)
        self._controller = None
        # graphical elements
        #titolo
        self._title = None
        #riga 1
        self._txtCompAeree = None
        self._btn_analizzai_aeroporti  = None
        #riga 2
        self.dd_apart = None
        self._btn_aeroporti_adiacenti=None

        #riga 3
        self._txtfld_Maxntrat=None
        self.dd_adest  = None
        self._btn_test_connessione  = None


    def load_interface(self):
        # title
        self._title = ft.Text("FlightDelays", color="blue", size=24)
        self._page.controls.append(self._title)
        #=====================================================================================================

        #riga 1

        self._txtCompAeree = ft.TextField(
            label="inserisci un numero di compagnie aeree",

        )

        self._btn_analizzai_aeroporti = ft.ElevatedButton(text="Cerca",color="orange", on_click=self._controller.creaGrafo)

        row1 = ft.Row([ft.Container(width=350),
                       ft.Container(self._txtCompAeree, width=350),
                       ft.Container(self._btn_analizzai_aeroporti,width=350 )],
                      alignment=ft.MainAxisAlignment.CENTER)

        #=====================================================================================================

        #riga 2

        self.dd_apart = ft.Dropdown(label="inserisci aereoporto di partenza", disabled=True)
        self._btn_aeroporti_adiacenti = ft.ElevatedButton(text="Cerca",color="orange", on_click=self._controller.calcolaVicini)
        row2=ft.Row([ft.Container(width=350),
                     ft.Container(self.dd_apart,width=350),
                     ft.Container(self._btn_aeroporti_adiacenti ,width=350)],
                    alignment=ft.MainAxisAlignment.CENTER)

        #=====================================================================================================

        #riga 3

        self._txtfld_Maxntrat=ft.TextField(label="inserisci il numero massimo di tratte ", color="orange")
        self.dd_adest  = ft.Dropdown(label="inserisci aereoporto di arrivo",disabled=True)
        self._btn_test_connessione  = ft.ElevatedButton(text="Test Connessione",disabled=True,on_click=self._controller.TestConnessione)
        row3=ft.Row([ft.Container(self._txtfld_Maxntrat,width=350),
                     ft.Container(self.dd_adest ,width=350),
                     ft.Container(self._btn_test_connessione,width=350)],
                    alignment=ft.MainAxisAlignment.CENTER)

        #=====================================================================================================
        #list view
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        self._page.controls.append(row1)
        self._page.controls.append(row2)
        self._page.controls.append(row3)
        self._page.controls.append(self.txt_result)
        self._page.update()

    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def create_alert(self, message):
        dlg = ft.AlertDialog(title=ft.Text(message))
        self._page.dialog = dlg
        dlg.open = True
        self._page.update()

    def update_page(self):
        self._page.update()
