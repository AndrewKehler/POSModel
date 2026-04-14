# sale.py
'''
Sale class for our POS system.
'''
from pos.sale_line_item import SaleLineItem
from datetime import date, datetime
class Sale: 
    '''
    __init__(self, id, date, total, gst, pst, customer_total, sale_receipt)
    initializer for the sale.

    id = an integer representing the id of the sale
    date = a DateTime object representing the date of the sale
    total = a float representing the total price of the sale
    gst = a float representing the gst of the sale
    pst = a float representing the pst of the sale
    customer_total = a float representing the customer total price

    lineItems = a list of lineItems the sale has.
    saleReceipt = a string representing the sale receipt
    '''

    def __init__(self, id, date, total, gst, pst, customer_price):
        self.id = id
        self.date = date
        self.total = total
        self.gst = gst
        self.pst = pst
        self.customer_price = customer_price

        self.lineItems = []
        self.saleReceipt = None

    '''
    __eq__(self, other)
    determines how two sales are compared by '=='

    Compares by date, total, gst, pst, customer_price to determine quality
    '''
    def __eq__(self, other):
        if (other == None):
            return False
        if (self.date==other.date and
            self.total==other.total and
            self.gst==other.gst and
            self.pst==other.pst and
            self.customer_price==other.customer_price):
            return True
        return False
    
    '''
    __str__(self)
    determines how a sale is represented as a string
    '''
    def __str__(self):
        return f"Sale({self.id}, {self.date}, {self.total}, {self.gst}, {self.pst}, {self.customer_price})"
    
    '''
    get_number_sale_line_items()
    returns the number of line items in lineItems
    '''
    def get_number_sale_line_items(self):
        return len(self.lineItems)
    

    '''
    calculateTotal()
    calculates the total cost of the sale without tax.
    '''
    def calculateTotal(self):
        for i in self.lineItems:
            self.total += round(i.price * i.quantity,2)

    '''
    calculateGST()
    Calculates the gst of the sale
    '''
    def calculateGST(self):
        self.gst = round(self.total * 0.05, 2)

    '''
    calculatePST()
    calculates the PST of the sale
    '''
    def calculatePST(self):
        self.pst = round(self.total * 0.07,2)

    '''
    calcCustTotal()
    calculates the total the customer pays.
    '''
    def calcCustTotal(self):
        self.customer_price = round(self.total + self.pst + self.gst, 2)

    '''
    calculateDate()
    calculates the date of the sale.
    '''
    def calculateDate(self):
        self.date = datetime.now().date()
    '''
    calculateData()
    calls all calculate methods with one call
    '''
    def calculateData(self):
        self.calculateTotal()
        self.calculateGST()
        self.calculatePST()
        self.calcCustTotal()
        self.calculateDate()

    '''
    get_sale_receipt(self)
    returns the sale receipt of the sale after finishing
    '''
    def get_sale_receipt(self):
        return self.saleReceipt