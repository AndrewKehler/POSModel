# product.py
'''
Product class for our POS system.
'''
class Product:
    '''
    __init__(self, upc, name, price)
    initlializer for the product.
    
    upc = a string to represent the upc code for the product
    name = a string to represent the name of the product
    price = a float to represent the price of the product
    '''
    def __init__(self, upc, name, price):
        self.upc = upc
        self.description = name
        self.price = price

    '''
    __eq__(self, other)
    determines how two procucts are compared by '=='

    Compares upc, name and price to determine equality.
    '''
    def __eq__(self, other):
        if(other == None):
            return False
        if(self.upc==other.upc and self.description ==other.description and self.price == other.price):
            return True
        else:
            return False

'''TODO string repr code below'''