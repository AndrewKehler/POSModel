# product_dao_json.py
import json
import os
from pos.product import Product
from pos.configuration import Configuration
from pos.exception.illegal_access_exception import IllegalAccessException
from pos.exception.illegal_operation_exception import IllegalOperationException

from pos.dao.product_dao import ProductDAO
from pos.dao.product_decoder import ProductDecoder
from pos.dao.product_encoder import ProductEncoder


class ProductDAOJSON:
    '''
    __init__(self)
    Initializer for the product_dao_json class.

    catalogue = a list of products in the system.
    '''
    def __init__(self):
        self.catalogue = []
        self.config = Configuration()
        if self.config.autosave:
            self.load_products()

    '''
    load_products()
    loads the products from the products.json file.
    '''
    def load_products(self):
        if os.path.exists(self.config.products_file):
            with open(self.config.products_file, 'r') as products:
                data = json.load(products, cls=ProductDecoder)
                self.catalogue = data

    '''
    write_products()
    writes the catalogue to the producst.json file.
    '''
    def write_products(self):
        with open(self.config.products_file, 'w') as products:
            json.dump(self.catalogue, products, cls=ProductEncoder)


    '''
    create_product(self, product)
    creates a product in the POS system.

    input: product to be created

    output: Product that was created
    '''
    def create_product(self, product):
        for i in self.catalogue:
            if (i.upc == product.upc):
                raise IllegalOperationException
        self.catalogue.append(product)  
        if self.config.autosave:
            self.write_products()
        return product
    
    '''
    search_product(self, key)
    Searches the catalogue by upc to retrieve the product.

    input: key, a string representing a upc code.
    
    output: Either None if not logged in, or the product with the matching upc code.
    '''
    def search_product(self, key):
        for i in self.catalogue:
            if i.upc == key:
                return i
        return None
        
    '''
    retrieve_products(self, search_string)
    Searches the catalogue for any product that has the key in its product name

    input: a string to represent what is looked for in a product name

    output: a list of all products that contain the key in its name.

    '''
    def retrieve_products(self, search_string):
        li = []
        for i in self.catalogue:
            if search_string in i.description and i not in li:
                li.append(i)
        return li
    
    '''
    update_product(upc, key, product)
    Searches for the product to update by upc, then updates the content of the product by the input information.

    input: strings representing a upc to find, and a new product

    output: none
    '''
    def update_product(self, key, product):
        test = self.search_product(product.upc)
        if(len(self.catalogue) == 0):
            raise IllegalOperationException
        
        if(product.upc == key or test == None):
            index = self.catalogue.index(self.search_product(key))
            self.catalogue[index] = product
            if self.config.autosave:
                self.write_products()
            return True
        else:
            raise IllegalOperationException
    '''
    delete_product(self, key)
    Searches for the matching upc and removes the product from the catalogue.

    input: a string representing a product upc

    output: true if deleted, exception if not.
    '''
    def delete_product(self, key):
        prdct = self.search_product(key)
        if prdct == None:
            raise IllegalOperationException
        index = self.catalogue.index(prdct)
        self.catalogue.pop(index)
        if self.config.autosave:
            self.write_products()
        return True
    
    '''
    list_products()
    Returns the catalogue.
    '''
    def list_products(self):
        return self.catalogue