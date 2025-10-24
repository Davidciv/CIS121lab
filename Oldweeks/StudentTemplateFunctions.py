"""
Lab 7
Functions and List review
"""




#Problem 1

def calc_toll(hour, is_morning, is_weekend):
	### Your code here ###
	if is_morning == True  and hour == 12:
		hour = 0
	elif is_morning == False:
		hour = hour + 12
	
	
	if is_weekend:
		if hour<7:
			return 1.05
		elif hour >= 7 and hour< 20:  #7am - 7:59pm
			return 2.95
		else:
			return 1.10
			
	else:
		if hour<7:
			return 1.15
		if hour  >=7 and hour<10: #7am - 9:59am
			return 2.95
		elif hour >=10 and hour< 15: #10am -2:59pm
			return 1.90
		elif hour>= 15 and hour<20: #3pm - 7:59pm
			return 3.95
		else:
			return 1.40	
		
#Problem 2

### Your code here ###


def LCM(a, b):
    return abs(a * b) // math.gcd(a, b)

		
"""
#Problem 3


def factorial
	### Your code here ###
if n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n+1):
            result *= i
        return result

# Example 
print(factorial(14))  
def combination(m,k):

def combination
	### Your code here ###
"""
return factorial(m) // (factorial(k) * factorial(m - k))



if __name__ == '__main__':
	#print(calc_toll(8, True, False))  #answer 2.95
	#print(calc_toll(1, False, False)) #answer 1.9
	#print(calc_toll(3, False, True))  #answer 2.15
	#print(calc_toll(5, True, True))   #answer 1.05


	""" Uncomment this when working on Problem 2
	
	if LCM(10,25) == 50:
		print("LCM(10,25) is correct")
	else:
		print(f"LCM(10,25) is incorrect.  You got {LCM(10,25)}, but the correct answer should be 50.")
	if LCM(90,342) == 1710:
		print("LCM(90,342) is correct")
	else:
		print(f"LCM(90,342) is incorrect. You got {LCM(90,342)}, but the correct answer should be 1710.")
	if LCM(45,240) == 720:
		print("LCM(45,240) is correct")
	else:
		print(f"LCM(45,240) is incorrect.  You got {LCM(45,240)}, but the correct answer should be 720.")
	"""


	""" Uncomment this when working on Problem 3
	
	for i in range(10):
		for j in range(i+1):
			print(int(combination(i,j)), end=' ')
		print()
	"""	






