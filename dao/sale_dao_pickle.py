# sale_dao_pickle.py
from pickle import dump, load
import os
from pos.dao.sale_dao import SaleDAO
from pos.sale import Sale
from pos.configuration import Configuration

class SaleDAOPickle(SaleDAO):
    '''
    __init__(self)
    Initializer for the sale_dao_pickle class.

    sales = a dictionary of sales in the system where keys are the sale ID.
    '''
    def __init__(self):
        self.sales = {}
        self.config = Configuration()
        if self.config.autosave:
            self.load_sales()
        

    '''
    load_sales()
    loads the sale from the sales.dat file
    '''
    def load_sales(self):
        if os.path.exists(self.config.sales_file):
            with open(self.config.sales_file, 'rb') as sales:
                self.sales = load(sales) 

    '''
    write_sales()
    writes the sale dictionary to the sales.dat file
    '''
    def write_sales(self):
        with open(self.config.sales_file, "wb") as sales:
            dump(self.sales, sales)


    '''
    search_sale(id)
    searches the sale dictionary for a sale.

    input: an id to search for
    output: the sale if found, None if not.
    '''
    def search_sale(self, key):
        if key in self.sales:
            return self.sales[key]
        return None
    
    '''
    create_sale(sale)
    adds the sale to the sale dictionary of sales

    '''
    def create_sale(self, sale):
        self.sales[sale.id] = sale
        if self.config.autosave:
            self.write_sales()

    '''
    list_sales()
    creates an list from the sales dictionary and returns it

    input: nothing
    output: a list of sales
    '''
    def list_sales(self):
        li = []
        for id in self.sales:
            li.append(self.sales[id])
        return li 