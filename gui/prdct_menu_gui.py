from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import *
from pos.controller import Controller
from pos.gui.warning_gui import WarningGUI
from pos.gui.popup import PopUp
from pos.gui.table_model import TableModel


'''
layout for the product menu. Uses a tab layout
each tab layout is defined in an internal function.
'''
class ProductMenuGui(QTabWidget):
    def __init__(self, controller):
        super().__init__()
        self.controller = controller
        self.warning = WarningGUI()
        self.success = PopUp("Success!")
        self.setMinimumWidth(400)
        self.setTabPosition(QTabWidget.TabPosition.North)
        self.addTab(self.newProductLayout(), "Add new product")
        self.addTab(self.searchProductLayout(), "Search product by UPC")
        self.addTab(self.rtrvByTxtLayout(), "Retrieve products by text")
        self.addTab(self.updatePrdctLayout(), "Change product data")
        self.addTab(self.productListLayout(), "Product List")
    

    '''
    The layout for the Add new product tab in the product menu.
    '''
    def newProductLayout(self):
        widget = QWidget()
        layout1 = QGridLayout()
        back = QPushButton()
        back.setText("Return to Main Menu")
        back.clicked.connect(self.backClick)

        upc = QLabel()
        upc.setText("Enter the Product UPC: ")
        self.upc_in = QLineEdit()
        self.upc_in.setMaximumHeight(20)

        desc = QLabel()
        desc.setText("Product description: ")
        self.desc_in = QLineEdit()
        self.desc_in.setMaximumHeight(20)

        price = QLabel()
        price.setText("Product Price: ")
        self.price_in = QLineEdit()
        self.price_in.setMaximumHeight(20)

        createBtn = QPushButton()
        createBtn.setText("Create Product")
        createBtn.clicked.connect(self.createPrdct)

        layout1.addWidget(upc, 0, 0)
        layout1.addWidget(self.upc_in, 0,1)
        layout1.addWidget(desc, 1, 0)
        layout1.addWidget(self.desc_in, 1, 1)
        layout1.addWidget(price, 2,0)
        layout1.addWidget(self.price_in, 2,1)
        layout1.addWidget(createBtn, 3,1)
        layout1.addWidget(back, 3,0)

        widget.setLayout(layout1)
        return widget
    
    '''
    The layout for the search product tab in the product menu.
    '''
    def searchProductLayout(self):
        widget = QWidget()
        layout = QGridLayout()
        back = QPushButton()
        back.setText("Return to Main Menu")
        back.clicked.connect(self.backClick)

        rmvPrdct = QPushButton()
        rmvPrdct.setText("Remove Product")
        rmvPrdct.clicked.connect(self.removePrdct)

        search = QLabel()
        search.setText("Enter the Product UPC: ")
        self.searchIn = QLineEdit()
        searchBtn = QPushButton()
        searchBtn.setText("Search")
        searchBtn.clicked.connect(self.searchPrdct)

        upcL = QLabel()
        upcL.setText("UPC: ")
        descL = QLabel()
        descL.setText("Description: ")
        priceL = QLabel()
        priceL.setText("Price: ")

        self.sUpc = QLabel()
        self.sUpc.setText("")
        self.sDesc = QLabel()
        self.sDesc.setText("")
        self.sPrice = QLabel()
        self.sPrice.setText("")

        layout.addWidget(search, 0, 0)
        layout.addWidget(self.searchIn, 0, 1)
        layout.addWidget(searchBtn, 0 ,2)
        layout.addWidget(upcL, 1,0)
        layout.addWidget(self.sUpc, 1,1)
        layout.addWidget(descL,2,0)
        layout.addWidget(self.sDesc,2,1)
        layout.addWidget(priceL,3,0)
        layout.addWidget(self.sPrice,3,1)
        layout.addWidget(back,4,0)
        layout.addWidget(rmvPrdct,4,2)

        widget.setLayout(layout)
        return widget


    '''
    The layout for the retrieve product tab in the product menu.
    '''
    def rtrvByTxtLayout(self):
        widget = QWidget()
        layout1 = QVBoxLayout()
        layout2 = QHBoxLayout()
        layout3 = QGridLayout()

        back = QPushButton()
        back.setText("Return to Main Menu")
        back.setMaximumWidth(130)
        back.clicked.connect(self.backClick)

        retrieve = QLabel()
        retrieve.setText("Search for: ")
        self.retrieveIn = QLineEdit()
        retrieveBtn = QPushButton()
        retrieveBtn.setText("Retrieve")
        retrieveBtn.clicked.connect(self.retrievePrdcts)

        #initiated for empty table
        baseModel = TableModel([[0,0,0]])

        self.tabData = []
        self.rTable = QTableView()
        self.rTable.setModel(baseModel)
        self.rTable.setColumnWidth(1,200)

        layout2.addWidget(retrieve)
        layout2.addWidget(self.retrieveIn)
        layout2.addWidget(retrieveBtn)

        layout1.addLayout(layout2)
        layout1.addWidget(self.rTable)
        layout3.addWidget(back, 0, 0)
        layout3.addWidget(QLabel(), 0, 1)
        layout1.addLayout(layout3)

        widget.setLayout(layout1)
        return widget

    '''
    The layout for the update product tab in the product menu.
    '''
    def updatePrdctLayout(self):
        widget = QWidget()
        layout1 = QGridLayout()

        back = QPushButton()
        back.setText("Return to Main Menu")
        back.setMaximumWidth(130)
        back.clicked.connect(self.backClick)

        srchPrdct = QLabel()
        srchPrdct.setText("Enter the Product UPC: ")
        self.srchIn = QLineEdit()

        upc = QLabel()
        upc.setText("New UPC: ")
        self.newUpc = QLineEdit()

        desc = QLabel()
        desc.setText("New Description: ")
        self.newDesc = QLineEdit()

        price = QLabel()
        price.setText("New Price: ")
        self.newPrice = QLineEdit()

        updateBtn = QPushButton()
        updateBtn.setText("Update Product Details")
        updateBtn.clicked.connect(self.updatePrdct)

        layout1.addWidget(srchPrdct, 0, 0)
        layout1.addWidget(self.srchIn, 0, 1)
        layout1.addWidget(upc, 1,0)
        layout1.addWidget(self.newUpc, 1,1)
        layout1.addWidget(desc, 2,0)
        layout1.addWidget(self.newDesc, 2,1)
        layout1.addWidget(price, 3,0)
        layout1.addWidget(self.newPrice, 3,1)
        layout1.addWidget(back, 4,0)
        layout1.addWidget(updateBtn, 4,1)

        widget.setLayout(layout1)
        return widget
    '''
    The layout for the product list tab in the product menu.
    '''
    def productListLayout(self):
        widget = QWidget()
        layout = QVBoxLayout()

        back = QPushButton()
        back.setText("Return to Main Menu")
        back.setMaximumWidth(130)
        back.clicked.connect(self.backClick)

    
        self.allTable = QTableView()

        self.updateTable()

        layout.addWidget(self.allTable)
        layout.addWidget(back)
        widget.setLayout(layout)
        return widget


    '''
    defines what happens when the create product button is pressed.
    calls the controller create_product method. Executes a warning widget if an error occurs.
    '''
    def createPrdct(self):
        try:
            self.controller.create_product(self.upc_in.text(), self.desc_in.text(), round(float(self.price_in.text()), 2))
            self.success.exec()
            self.updateTable()
        except Exception as e:
            self.warning.setText(f"An error occured: {type(e).__name__}.\nInformation is likely invalid, or UPC exists.")
            self.warning.exec()

    '''
    defines qwhat happens when the search product button is pressed
    calls the controller search_product method and populates labels with data. 
    executes a warning if an error occurs.
    '''
    def searchPrdct(self):
        try:
            prdct = self.controller.search_product(self.searchIn.text())
            self.sUpc.setText(prdct.upc)
            self.sDesc.setText(prdct.description)
            self.sPrice.setText(f"{prdct.price:.2f}")
        except Exception as e:
            self.warning.setText(f"An error occured: {type(e).__name__}.\nUPC likely does not exist.")
            self.warning.exec()

    '''
    defines what happens when the retrieve products button is pressed
    calls the controller retrieve_products method and populates a table with data
    executes a warning if no products are found or if an error occurs.
    '''
    def retrievePrdcts(self):
        try:
            li = self.controller.retrieve_products(self.retrieveIn.text())
            if len(li)!= 0:
                self.tabData = []
                for i in li:
                    self.tabData.append([i.upc, i.description, float(i.price)])
                model = TableModel(self.tabData)
                self.rTable.setModel(model)
            else:
                self.warning.setText("No products found.")
                self.warning.exec()
        except Exception as e:
            self.warning.setText(f"An error occured: {type(e).__name__}.")
            self.warning.exec()

    '''
    Defines what happens when the update product button is clicked
    calls the controller update product method and executes an error if occured
    '''
    def updatePrdct(self):
        try:
            self.controller.update_product(self.srchIn.text(), self.newUpc.text(), self.newDesc.text(), float(self.newPrice.text()))
            self.success.exec()
            self.updateTable()
        except Exception as e:
            self.warning.setText(f"An error occured: {type(e).__name__}.\nValid product likely not found or information invalid. ")
            self.warning.exec()
    '''
    Defines what happens when the remove product button is clicked.
    calls the controller delete_product method and asks for confirmation before removing 
    the product from the system.
    '''
    def removePrdct(self):
        try:
            popUp = PopUp("Are you sure you want to delete this product?")
            popUp.yesNo()
            btn = popUp.exec()
            if btn == QMessageBox.StandardButton.Yes:
                self.controller.delete_product(self.searchIn.text())
                self.sUpc.setText("")
                self.sDesc.setText("")
                self.sPrice.setText("")
                self.success.exec()
                self.updateTable()
        except Exception as e:
            self.warning.setText(f"An error occured: {type(e).__name__}.\nValid product likely not found.")
            self.warning.exec()
    
    '''
    updates the total product list seen in the product list tab.
    called each time the product list is changed.
    '''
    def updateTable(self):
        li = self.controller.list_products()
        data = [[0,0,0]]
        if len(li) != 0:
            data = []
            for i in li:
                data.append([i.upc, i.description, float(i.price)])
        model = TableModel(data)
        self.allTable.setModel(model)
        self.allTable.setColumnWidth(1,200)

        '''
    defines what happens when the back button is pressed
    calls the pos_gui regScreen to backtrack.
    '''
    def backClick(self):
        self.parent().regScreen()


