from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *

class PopUp(QMessageBox):
    '''
    Layout for pop-up windows.
    '''
    def __init__(self, text= ""):
        super().__init__()
        self.setText(text)
        self.setWindowTitle("")
        self.setIcon(QMessageBox.Icon.Information)
        
    '''
    adds yes or no standardbuttons to the message
    '''
    def yesNo(self):
        self.setStandardButtons(QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
