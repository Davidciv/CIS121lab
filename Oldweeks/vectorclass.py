
import math 
class Vector:
	def __init__(self,a,b):
		self.a = a  
		self.b = b 

	def magnitude(self):
		return math.sqrt(self.a **2 + self.b ** 2)
        
	def __add__(self,other):
		return Vector(self.a+ other.a ,self.b+ other.b)
		
	def __lt__(self,other):
		if self.magnitude()< other.magnitude():
			return True
		else:
			return False


	def __str__(self):
		return f'{self.a}x + {self.b}y'
		
	def __eq__(self,other):
		if self.magnitude()== other.magnitude():
			return True 
		else:
			return False
