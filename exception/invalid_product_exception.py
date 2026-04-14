class InvalidProductException(Exception):
	''' Invalid Product '''
	def __str__(self):
		print("InvalidProductException")