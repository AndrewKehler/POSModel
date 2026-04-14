import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from pos.gui.menu_gui import MenuGui
from pos.gui.warning_gui import WarningGUI
class LoginGui(QWidget):
    """
    Layout for the login screen.
    """

    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.setMinimumSize(300, 100)
        self.layout1 = QGridLayout()

        self.user = QLabel("Username: ")
        self.user_in = QLineEdit()
        self.user_in.setMaximumHeight(20)

        self.pswd = QLabel("Password: ")
        self.pswd_in = QLineEdit()
        self.pswd_in.setMaximumHeight(20)
        self.pswd_in.setEchoMode(QLineEdit.EchoMode.Password)

        self.loginBtn = QPushButton()
        self.loginBtn.setText("Login")
        self.loginBtn.clicked.connect(self.loginClick)

        self.quitBtn = QPushButton()
        self.quitBtn.setText("Quit")
        self.quitBtn.clicked.connect(self.quitClicked)

        self.layout1.addWidget(self.user, 0, 0)
        self.layout1.addWidget(self.user_in, 0, 1) 
        self.layout1.addWidget(self.pswd, 1, 0)
        self.layout1.addWidget(self.pswd_in, 1, 1) 
        self.layout1.addWidget(self.loginBtn, 2,0)
        self.layout1.addWidget(self.quitBtn, 2,1)

        self.setLayout(self.layout1)

    '''
    loginClick()
    connected to the login button. Defines what happens on a login click

    calls the controller login method and takes the text fields as parameters.
    '''
    def loginClick(self):
        try:
            if self.controller.login(self.user_in.text(), self.pswd_in.text()):
                self.pswd_in.setText("")
                self.user_in.setText("")
                self.menu = MenuGui(self.controller)
                self.parent().progScreen(self.menu)    
        except:
            msg_box = WarningGUI("Error logging in.")
            msg_box.exec()
    
    def quitClicked(self):
        sys.exit()