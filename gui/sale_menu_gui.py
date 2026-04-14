from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from pos.controller import Controller
from pos.gui.warning_gui import WarningGUI
from pos.gui.popup import PopUp
from pos.gui.table_model import TableModel
from pos.exception.no_current_sale_exception import NoCurrentSaleException
from datetime import datetime

'''
layout for the sale menu. Uses a tab layout
each tab layout is defined in an internal function.
'''
class SaleMenuGUI(QTabWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.success = PopUp("Success!")
        self.warning = WarningGUI()
        self.setTabPosition(QTabWidget.TabPosition.North)
        self.addTab(self.initiateSaleLayout(), "Add new sale")
        self.addTab(self.searchSaleLayout(), "Search sale by ID")
        self.addTab(self.listAllSalesLayout(), "List all sales")
        self.addTab(self.printSaleReceiptLayout(), "Print sale receipt of a previous sale")
    '''
    defines the layout for the initiate sale layout. uses a stacked layout
    '''
    def initiateSaleLayout(self):
        widget = QWidget()
        layout = QStackedLayout()

        preInit = self.preInitLayout()
        layout.addWidget(preInit)

        postInit = self.postInitLayout()
        layout.addWidget(postInit)
        layout.setCurrentIndex(0)
        widget.setLayout(layout)

        return widget
    '''
    defines the layout at index 0 of the stack layout. before a sale is initialized.
    '''
    def preInitLayout(self):
        widget = QWidget()
        layout = QVBoxLayout()

        back = QPushButton()
        back.setText("Return to the main menu")
        back.clicked.connect(self.backClick)
        
        initiate = QPushButton()
        initiate.setText("Initiate sale")
        initiate.clicked.connect(self.initiateClick)

        layout.addWidget(initiate)
        layout.addWidget(back)

        widget.setLayout(layout)
        return widget
    '''
    defines the layout at index 1 of the stack layout. after a sale is initialized.
    '''
    def postInitLayout(self):
        widget = QWidget()
        layout1 = QGridLayout()

        layout2 = QHBoxLayout()
        layout3 = QHBoxLayout()

        back = QPushButton()
        back.setText("Return to the main menu")
        back.clicked.connect(self.backClick)

        upc = QLabel()
        upc.setText("Item UPC:")
        self.upc_in = QLineEdit()

        quantity = QLabel()
        quantity.setText("Quantity:")
        self.quantity_in = QLineEdit()

        add_button = QPushButton()
        add_button.setText('Add item')
        add_button.clicked.connect(self.addClick)

        finish = QPushButton()
        finish.setText("Finish current sale")
        finish.clicked.connect(self.finishClick)

        cancel = QPushButton()
        cancel.setText("Cancel current sale")
        cancel.clicked.connect(self.cancelClick)

        layout2.addWidget(back)
        layout2.addWidget(add_button)
        layout3.addWidget(finish)
        layout3.addWidget(cancel)
        layout1.addWidget(upc, 0,0)
        layout1.addWidget(self.upc_in,0,1)
        layout1.addWidget(quantity,1,0)
        layout1.addWidget(self.quantity_in,1,1)
        layout1.addLayout(layout2,2,0)
        layout1.addLayout(layout3,2,1)

        widget.setLayout(layout1)
        return widget

    '''
    defines the layout for the search sale tab of the sale menu
    '''
    def searchSaleLayout(self):
        widget = QWidget()
        layout = QGridLayout()

        back = QPushButton()
        back.setText("Return to Main Menu")
        back.setMaximumWidth(130)
        back.clicked.connect(self.backClick)

        search = QLabel()
        search.setText("Enter the Sale ID: ")
        self.search_in = QLineEdit()
        self.search_in.setMaximumHeight(20)

        search_button = QPushButton()
        search_button.setText("Search")
        search_button.clicked.connect(self.searchClick)

        id = QLabel()
        id.setText("ID: ")
        self.idL = QLabel()

        date = QLabel()
        date.setText("Date: ")
        self.dateL = QLabel()

        total = QLabel()
        total.setText("Customer Price: ")
        self.totalL = QLabel()

        layout.addWidget(search, 0, 0)
        layout.addWidget(self.search_in, 0, 1)
        layout.addWidget(search_button, 0, 2)
        layout.addWidget(id, 1,0)
        layout.addWidget(self.idL, 1,1)
        layout.addWidget(date, 2,0)
        layout.addWidget(self.dateL,2,1)
        layout.addWidget(total,3,0)
        layout.addWidget(self.totalL,3,1)
        layout.addWidget(back, 4, 0)

        widget.setLayout(layout)
        return widget
    '''
    defines the layout for the listallsales layout of the sale menu
    '''
    def listAllSalesLayout(self):
        widget = QWidget()
        layout = QGridLayout()

        self.allTable = QTableView()

        back = QPushButton()
        back.setText("Return to Main Menu")
        back.setMaximumWidth(130)
        back.clicked.connect(self.backClick)

        self.updateTable()

        layout.addWidget(self.allTable)
        layout.addWidget(back)
        widget.setLayout(layout)

        return widget
    '''
    defines the layout for the printsalereceipt layout of the sale menu
    '''
    def printSaleReceiptLayout(self):
        widget = QWidget()
        layout = QGridLayout()

        search = QLabel()
        search.setText("Enter the Sale ID: ")
        self.idIn = QLineEdit()
        self.idIn.setMaximumHeight(20)

        print_button = QPushButton()
        print_button.setText("Print sale receipt")

        back = QPushButton()
        back.setText("Return to Main Menu")
        back.setMaximumWidth(130)

        layout.addWidget(search, 1, 0)
        layout.addWidget(self.idIn, 1, 1)
        layout.addWidget(print_button, 2, 1)
        layout.addWidget(back, 2, 0)

        print_button.clicked.connect(self.printClick)
        back.clicked.connect(self.backClick)

        widget.setLayout(layout)
        return widget
    
    '''
    defines what happens when the initiate button is pressed in initiateSaleLayout
    instantiate a sale, then change the layout for item adding.
    '''
    def initiateClick(self):
        
        try:
            self.controller.initiate_sale()
            self.success.exec()
            self.widget(0).layout().setCurrentIndex(1)
        except:
            msg_box = WarningGUI("A sale is in already in progress")
            msg_box.exec()

    '''
    defines what happens when the add button is pressed in inititateSaleLayout
    adds a line item, then shows the line item in an external window.
    '''
    def addClick(self):
        
        try:
            self.controller.add_new_sale_line_item(int(self.quantity_in.text()), self.upc_in.text())
            self.success.exec()
            self.quantity_in.setText("")
            self.upc_in.setText("")
            self.showSaleLine()

        except Exception as e:
            self.warning.setText(f"An error occured: {type(e).__name__}.\nValid product likely not found.")
            self.warning.exec()
        
    '''
    defines what happens when the finish button is pressed in initiateSaleLayout
    prompts the user if they want to finish the sale then calls the controller
    finish_sale method, updates the table, and switches to the uninitialized page.
    '''
    def finishClick(self):
        try:
            popup=PopUp("Do you want to finish the sale?")
            popup.yesNo()
            btn = popup.exec()
            if btn == QMessageBox.StandardButton.Yes:
                sale = self.controller.finish_current_sale()
                self.updateTable()
                self.widget(0).layout().setCurrentIndex(0)
                receipt = sale.get_sale_receipt()
                self.showReceipt(receipt)

            
        except:
            msg_box = WarningGUI("Cannot finish a sale without adding at least one item.")
            msg_box.exec()

    '''
    defines what happens when the cancel button is pressed in initiateSaleLayout
    prompts the user yes or no to cancel the sale than calls the controller cancel_sale
    '''
    def cancelClick(self):
        try:
            popup = PopUp("Do you want to cancel?")
            popup.yesNo()
            btn = popup.exec()
            if btn == QMessageBox.StandardButton.Yes:
                self.controller.cancel_current_sale()
                self.widget(0).layout().setCurrentIndex(0)
        except:
            msg_box = WarningGUI("Cannot cancel sale without initializing.")
            msg_box.exec()

    '''
    defines what happens when the search button is pressed in searchSaleLayout
    calls the controller search_sale and parses through for the id, date, and cstmr price
    '''
    def searchClick(self):
        
        try:
            result = self.controller.search_sale(int(self.search_in.text()))
            self.idL.setText(f"{result.id}")
            self.dateL.setText(result.date.strftime("%Y-%m-%d"))
            self.totalL.setText(f"{result.customer_price:.2f}")
        except:
            msg_box = WarningGUI("Item does not exist.")
            msg_box.exec()
    

    '''
    defines what happens when the search button is pressed in printSaleReceiptLayout
    '''
    def printClick(self):

        try:
            sale = self.controller.search_sale(int(self.idIn.text()))
            if sale == None:
                raise NoCurrentSaleException
            self.showReceipt(sale.saleReceipt)
        except:
            msg_box = WarningGUI("Sale ID doesn't match any previous sales.")
            msg_box.exec()
    
    '''
    shows a single sale line item in an external window.
    '''
    def showSaleLine(self):
        self.saleLineWidget = QWidget()
        layout = QVBoxLayout()
        lineItem = self.controller.search_sale_line_item(len(self.controller.curSale.lineItems))
        str = lineItem.printSaleLineItem(self.controller.list_products())
        text = QPlainTextEdit()
        text.insertPlainText(str)
        text.setReadOnly(True)
        self.saleLineWidget.show()
        layout.addWidget(text)
        self.saleLineWidget.setLayout(layout)
        self.saleLineWidget.setMaximumSize(350,100)
    '''
    Shows a sale receipt in an external window.
    '''
    def showReceipt(self, receipt):
        self.receiptWidget = QWidget()
        layout = QVBoxLayout()
        text = QPlainTextEdit()
        text.insertPlainText(receipt)
        text.setReadOnly(True)
        layout.addWidget(text)
        self.receiptWidget.setLayout(layout)
        self.receiptWidget.setMinimumWidth(320)
        self.receiptWidget.show()
        
    '''
    updates the total sale list seen in the sale list tab.
    called each time the sale list is changed.
    '''
    def updateTable(self):
        li = self.controller.list_sales()
        data = [[0,0,0]]
        if len(li) != 0:
            data = []
            for i in li:
                data.append([i.date, float(i.total), float(i.customer_price)])
        model = TableModel(data)
        self.allTable.setModel(model)
        self.allTable.setColumnWidth(1,200)

    '''
    defines what happens when the back button is pressed
    calls the pos_gui regScreen to backtrack.
    '''
    def backClick(self):
        self.parent().regScreen()