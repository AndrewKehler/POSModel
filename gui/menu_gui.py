from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from pos.controller import Controller
from pos.gui.prdct_menu_gui import ProductMenuGui
from pos.gui.sale_menu_gui import SaleMenuGUI
from pos.gui.popup import PopUp
class MenuGui(QWidget):
    """
    Layout for the menu screen.
    """
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.prdctMenu = ProductMenuGui(self.controller)
        self.saleMenu = SaleMenuGUI(self.controller)

        self.setMinimumSize(300, 100)
        self.layout1 = QGridLayout()
        
        self.logoutBtn = QPushButton()
        self.logoutBtn.setText("Logout")
        self.logoutBtn.clicked.connect(self.logoutClick)

        self.prdctBtn = QPushButton()
        self.prdctBtn.setText("Product Menu")
        self.prdctBtn.clicked.connect(self.prdctClick)

        self.saleBtn = QPushButton()
        self.saleBtn.setText("Sale Menu")
        self.saleBtn.clicked.connect(self.saleClick)

        self.layout1.addWidget(self.prdctBtn, 0, 0)
        self.layout1.addWidget(self.saleBtn, 1,0)
        self.layout1.addWidget(self.logoutBtn, 2, 0)

        self.setLayout(self.layout1)


    '''
    defines what happens when the logout button is clicked
    calls the controller logout and sends the screen back to the login
    '''
    def logoutClick(self):
        popup = PopUp("Are you sure you want to logout?")
        popup.yesNo()
        btn = popup.exec()
        if btn == QMessageBox.StandardButton.Yes:
            self.controller.logout()
            self.parent().regScreen()

    '''
    defines what happens when the product menu button is clicked
    progresses to the product menu screen.
    '''
    def prdctClick(self):
        self.parent().progScreen(self.prdctMenu)
    '''
    defines what happens when the sales menu button is clicked
    progresses to the sale menu screen.
    '''
    def saleClick(self):
        self.parent().progScreen(self.saleMenu)
        pass