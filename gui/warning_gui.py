from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *

class WarningGUI(QMessageBox):
    '''
    Layout for warning pop-up windows.
    '''
    def __init__(self, text= ""):
        super().__init__()
        self.setText(text)
        self.setWindowTitle("Error")
        self.setIcon(QMessageBox.Icon.Warning)
