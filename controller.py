# controller.py
from pos.product import Product
from pos.sale import Sale
from pos.sale_line_item import SaleLineItem
from pos.dao.product_dao_json import ProductDAOJSON
from pos.dao.sale_dao_pickle import SaleDAOPickle
from pos.configuration import Configuration
import hashlib
from pos.exception.invalid_login_exception import InvalidLoginException
from pos.exception.duplicate_login_exception import DuplicateLoginException
from pos.exception.invalid_logout_exception import InvalidLogoutException
from pos.exception.illegal_access_exception import IllegalAccessException
from pos.exception.illegal_operation_exception import IllegalOperationException
from pos.exception.no_current_sale_exception import NoCurrentSaleException
from pos.exception.invalid_product_exception import InvalidProductException

NUMBER_SPACE = 7
'''
The Controller for our POS system backend.
'''
class Controller:
    '''
    __init__(self)
    Initializer for the controller class.

    loggedIn = the current login status.
    productDAOJSON = the ProductDAOJSON object utilized by the controller
    '''
    def __init__(self):
        self.loggedIn= False
        self.config = Configuration()
        self.users = {}
        self.productDAOJSON = ProductDAOJSON()
        self.saleDAOPickle = SaleDAOPickle()
        self.curSale = None



    '''
    login(self, user, pswrd):
    Logs in a user if the username and password is correct, and if the user is not already logged in.

    input: two strings representing a username, and password respectively.

    Output: a boolean. Whether the user successfully logs in.
    '''
    def login(self, user, pswrd):
        self.read_users()
        pswrdHash = self.get_password_hash(pswrd)
        if(user not in self.users or self.users[user]!=pswrdHash):
            raise InvalidLoginException
            return False
        if(self.loggedIn):
            raise DuplicateLoginException
            return False
        else:
            self.loggedIn = True
            return True
            
    
    '''
    logout(self):
    Logs out a user if they are not currently logged out.

    input: nothing

    output:a boolean. Whether the user successfully logged out.
    '''
    def logout(self):
        if(self.loggedIn):
            self.loggedIn = False
            return True
        raise InvalidLogoutException
        return False
    '''
    read_users()
    Reads the users.txt file and stores the name and hash in the users dictionary.
    '''
    def read_users(self):
        with open("pos/records/users.txt") as file:
            for line in file:
                line = line.rstrip()
                line = line.split(',')
                self.users[line[0]] = line[1]


    '''
    get_password_hash(password)
    Encrypts an input password to a hash object using sha256

    output: a hash password
    
    '''
    def get_password_hash(self, password):
        encoded_password = password.encode('utf-8')     
        hash_object = hashlib.sha256(encoded_password)      
        hex_dig = hash_object.hexdigest()
        return hex_dig
    
    '''
    create_product(self, upc, name, price)
    creates a product  in the POS system if the user is logged in.

    input: strings represents a UPC code and product name, and a float representing price.

    output: Product that was created
    '''
    def create_product(self, upc, name, price):
        if not self.loggedIn:
            raise IllegalAccessException
        
        product = Product(upc, name, price)
        return self.productDAOJSON.create_product(product)
    
    
    '''
    search_product(self, upc)
    Searches the catalogue by upc to retrieve the product.

    input: a string representing a upc code.
    
    output: Either None if not logged in, or the product with the matching upc code.
    '''
    def search_product(self, upc):
        if not (self.loggedIn):
            raise IllegalAccessException
        return self.productDAOJSON.search_product(upc)
        
    

    '''
    retrieve_products(self, key)
    Searches the catalogue for any product that has the key in its product name

    input: a string to represent what is looked for in a product name

    output: a list of all products that contain the key in its name.

    '''
    def retrieve_products(self, key):
        if(self.loggedIn):
            return self.productDAOJSON.retrieve_products(key)
        raise IllegalAccessException
    
    '''
    update_product(upc, newUpc, newName, newPrice)
    Searches for the product to update by upc, then updates the content of the product by the input information.

    input: strings representing a upc to find, a new upc, a new name, and a new price.

    output: A boolean. Whether the product was updated.
    '''
    def update_product(self, upc, newUpc, newName, newPrice):
        if not self.loggedIn:
            raise IllegalAccessException
        new_product = Product(newUpc, newName, newPrice)
        return self.productDAOJSON.update_product(upc, new_product)
    
    '''
    delete_product(self, upc)
    Searches for the matching upc and removes the product from the catalogue.

    input: a string representing a product upc

    output: True if deleted, exception if not.
    '''
    def delete_product(self, upc):
        if not self.loggedIn:
            raise IllegalAccessException
        return self.productDAOJSON.delete_product(upc)
       
    
    '''
    list_products()
    Returns the catalogue.
    '''
    def list_products(self):
        if not self.loggedIn:
            raise IllegalAccessException
        return self.productDAOJSON.list_products()
        
    '''
    add_sale(sale)
    adds a sale to sales dictionary. the keys are the sale id.

    input: a sale object to be added to the dictionary
    '''
    def add_sale(self, sale):
        self.saleDAOPickle.create_sale(sale)

    '''
    search_sale(id)
    searches the sale dictionary for a sale.

    input: an id to search for
    output: the sale if found, None if not.
    '''
    def search_sale(self, id):
        if not self.loggedIn:
            raise IllegalAccessException
        return self.saleDAOPickle.search_sale(id)
    
    '''
    search_sale_line_item(self, line)
    returns the sale_line_item at line of curSale if it exists, 
    returns None if it doesn't exist

    line = line number to search for, indexed from 1
    '''
    def search_sale_line_item(self, line):
        result = None
        if not self.loggedIn:
            raise IllegalAccessException
        if self.curSale == None:
            raise NoCurrentSaleException
        if self.curSale.lineItems[line -1] != None:
            result = self.curSale.lineItems[line -1]
        return result
            
    
    '''
    list_sales()
    creates an list from the sales dictionary and returns it

    input: nothing
    output: a list of sales
    '''
    def list_sales(self):
        if not self.loggedIn:
            raise IllegalAccessException
        return self.saleDAOPickle.list_sales()
    
    '''
    initiate_sale()
    Starts a sale to add items for purchase to. Sets the curSale to an empty sale.
    '''
    def initiate_sale(self):
        if not self.loggedIn:
            raise IllegalAccessException
        if self.curSale != None:
            raise IllegalOperationException
        self.curSale = Sale(None, None, 0.00, 0.00, 0.00, 0.00)
        return True
    
    '''
    get_current_sale()
    returns the current sale
    '''
    def get_current_sale(self):
        return self.curSale
    
    '''
    cancel_current_sale()
    cancels the current sale if it is not started yet.
    '''
    def cancel_current_sale(self):
        if not self.loggedIn:
            raise IllegalAccessException
        if self.curSale == None:
            raise NoCurrentSaleException
        self.curSale = None
    
    '''
    add_new_sale_line_item(id, upc)
    searches for a product in the catalogue, and adds its information 
    to a line item then adds that line item to the sale.

    input: a real number for the quantity, and a string representing a product upc

    '''
    def add_new_sale_line_item(self, quantity, upc):
        lineItem = None
        if not self.loggedIn:
            raise IllegalAccessException
        if self.curSale == None:
            raise NoCurrentSaleException
        product = self.search_product(upc)
        if product == None:
            raise InvalidProductException
        lineItem = SaleLineItem(len(self.curSale.lineItems)+1, quantity, product.price, upc)
        self.curSale.lineItems.append(lineItem)
        return lineItem
    
    '''
    create_sale_line_item(self, quantity, price, upc)
    adds a sale line item to the current sale
    '''
    def create_sale_line_item(self, quantity, price, upc):
        lineItem = None
        if not self.loggedIn:
            raise IllegalAccessException
        if self.curSale == None:
            raise NoCurrentSaleException
        lineItem = SaleLineItem(len(self.curSale.lineItems)+1, quantity, price, upc)
        if lineItem not in self.curSale.lineItems:
            self.curSale.lineItems.append(lineItem)
        return lineItem
    

    '''
    finish_current_sale()
    finishes the sale, adds a sale id, 
    calculates the sum of the sale, and prints the sale receipt.
    '''
    def finish_current_sale(self):
        finalSale = None
        if not self.loggedIn:
            raise IllegalAccessException
        if self.curSale == None:
            raise NoCurrentSaleException
        if len(self.curSale.lineItems) == 0:
            raise IllegalOperationException
        
        self.curSale.id = len(self.saleDAOPickle.sales)+1
        self.curSale.calculateData()
        self.curSale.saleReceipt = self.print_sale_receipt()
        self.add_sale(self.curSale)
        finalSale = self.curSale
        self.curSale = None
        return finalSale
    
    '''
    get_number_sales(self)
    returns the number of sales
    '''
    def get_number_sales(self):
        return len(self.saleDAOPickle.list_sales())
    
    '''
    print_sale_line_item(self, line)
    prints the sale line item from sales

    line = line to print from current sale, indexed from 1
    '''
    def print_sale_line_item(self, line):
        if not self.loggedIn:
            # print('Cannot print_sale_line_items if not logged in')
            raise IllegalAccessException
        if self.curSale == None:
            # print('Error in print_sale_line_item in controller.py: cannot print when curSale empty')
            raise NoCurrentSaleException
        if len(self.curSale.lineItems) == 0:
            # print('Error in print_sale_line_item: line number given is empty')
            return None
        return self.curSale.lineItems[line - 1].printSaleLineItem(self.productDAOJSON.list_products())
    
    '''
    print_sale_line_items(self)
    prints all sale line items in the current sale
    '''
    def print_sale_line_items(self):
        if not self.loggedIn:
            raise IllegalAccessException
        if self.curSale == None:
            # print('Error in print_sale_line_items in controller.py: cannot print when curSale does not exist')
            raise NoCurrentSaleException
        if len(self.curSale.lineItems) == 0:
            # print('Error in print_sale_line_items in controller.py: cannot print when curSale is empty')
            return None
        result = ''
        for line in range(1, len(self.curSale.lineItems) + 1):
            result += self.print_sale_line_item(line) #TODO use search_sale_line_item here i think
        return result
    
    '''
    print_sale_receipt(self)
    prints the sale receipt for the current sale
    '''
    def print_sale_receipt(self):
        result = None
        if not self.loggedIn:
            raise IllegalAccessException
        if self.curSale == None:
            raise NoCurrentSaleException
        if len(self.curSale.lineItems)==0:
            return None
        
        dashes = '-----------------------------------------------------------\n'
        space = ' '
        net_sale_space = NUMBER_SPACE - len(f'{self.curSale.total:.2f}')
        gst_space = NUMBER_SPACE - len(f'{self.curSale.gst:.2f}')
        pst_space = NUMBER_SPACE - len(f'{self.curSale.pst:.2f}')
        total_space = NUMBER_SPACE - len(f'{self.curSale.customer_price:.2f}')

        result = ''
        result += 'MARKET AT VICTORIA - SALES RECEIPT\n\n'
        result += f'Sale # {self.curSale.id}\n\n{dashes}'
        result += f'ITEM NAME                      -    QTY x   UNIT - SUBTOTAL\n\n'
        result += self.print_sale_line_items()
        result += dashes
        result += f'NET SALE                                         -'
        result += f'{net_sale_space*space}{self.curSale.total:.2f}\n'
        result += f'GST (5%)                                         -'
        result += f'{gst_space*space}{self.curSale.gst:.2f}\n'
        result += f'PST (7%)                                         -'
        result += f'{pst_space*space}{self.curSale.pst:.2f}\n'
        result += dashes
        result += f'TOTAL SALE                                       -'
        result += f'{total_space*space}{self.curSale.customer_price:.2f}\n'
    
        print(result)
        return result


