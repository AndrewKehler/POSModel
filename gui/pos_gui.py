import sys
from pos.configuration import Configuration
from pos.controller import Controller
from pos.gui.login_gui import LoginGui
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *

class PosGUI(QMainWindow):


    '''
    initializes the GUI. 

    screens = a list to keep memory of the previous widgets a user has accessed before.
    accessed as a stack.

    regrsdScrns = a dictionary of all screen that have been regressed before. Keys are the name of the objects class.
    '''
    def __init__(self):
        #we may want to store a reference to each GUI object in an internal dictionary to avoid circular imports.
        super().__init__()
        # set autosave to True to ensure persistence is working
        self.configuration = Configuration()
        self.configuration.__class__.autosave = True
        # Continue here with your code!
        self.controller = Controller()
        self.screens = []
        self.regrsdScrns = {}

        self.setWindowTitle("group019 POS")

        self.login = LoginGui(self.controller)
        self.progScreen(self.login)


    '''
    progScreen(widget)
    progresses the widget to the next screen. 
    Saves the old screen in a stack if it exists.

    checks the dictionary if the screen to be traversed to has been traversed to before
    uses the dictionary traverse if so.
    widget = the new gui object to traverse to.
    '''
    def progScreen(self, widget):
        old = self.takeCentralWidget()
        if old is not None:
            self.screens.append(old)
        if type(widget).__name__ in self.regrsdScrns:
            self.setCentralWidget(self.regrsdScrns[type(widget).__name__])
            self.adjustSize()
        else:
            self.setCentralWidget(widget)
            self.adjustSize()

    '''
    regScreen()
    regresses the widget to the previous screen in the menu stack.
    saves the regressed screen to a dictionary with the class name so we can
    progress to previously regressed screens.
    '''
    def regScreen(self):
        old = self.takeCentralWidget()
        self.regrsdScrns[type(old).__name__] = old
        self.setCentralWidget(self.screens.pop())
        self.adjustSize()

        
def main():
    app = QApplication(sys.argv)
    window = PosGUI()
    window.show()
    app.exec()

if __name__ == '__main__':
    main()
