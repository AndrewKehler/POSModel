# sale_line_item.py
'''
SaleLineItem class for our POS system.
'''

NAME_SPACE = 31
NUMBER_SPACE = 7


class SaleLineItem:
    '''
    __init__(self, code, quantity, price, upc)
    initializer for the SaleLineItem.

    code = an integer to represent the code of the line item
    quantity = a float to represent the quantity of products in the line item
    price = a float to represent the price of the line item
    upc = a string to represent the upc code for the product in the line item
    '''
    def __init__(self, code, quantity, price, upc):
        self.code = code
        self.quantity = quantity
        self.price = price
        self.upc = upc

    '''
    __eq__(self, other)
    determines how two SaleLineItems are compared by '=='

    Compares by code, quantity, price, upc to determine equality
    '''
    def __eq__(self, other):
        if (other == None):
            return False
        if (self.code==other.code and self.quantity == other.quantity and self.price==other.price and self.upc==other.upc):
                return True
        return False
    
    '''
    printSaleLineItem(self, catalogue)
    prints a SaleLineItem

    catologue = list of products
    '''
    def printSaleLineItem(self, catalogue):
        product = None
        for temp in catalogue:
            if self.upc==temp.upc:
                product = temp
        if product==None:
            # print('Error in printSaleLineItem in sale_line_item.py: product was not found in catalogue')
            return 
        name_spaces = NAME_SPACE - len(product.description)
        quantity_space = NUMBER_SPACE - len(f'{self.quantity:.2f}')
        indiv_price_space = NUMBER_SPACE - len(f'{self.price:.2f}')
        line_total = self.quantity * self.price
        line_price_space = NUMBER_SPACE - len(f'{line_total:.2f}')
        space = ' '

        
        result = f'{product.description}{name_spaces*space}-{quantity_space*space}{self.quantity:.2f} x{indiv_price_space*space}{self.price:.2f} -{line_price_space*space}{line_total:.2f}\n'
        
        # print(result)
        return result
        
        
        