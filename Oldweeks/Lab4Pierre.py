'''
02/07/2025
Pierre David Akoiblin
'''

def get_proper_divisors(num):
	return [i for i in range(1, num) if num % i == 0]

upper_bond = int(input("Enter the upper bond"))



def classify_number(upper_bond):
	
	deficient_count=0
	perfect_count=0
	abundant_count=0

	for num in range(1,upper_bond + 1):
		proper_divisors_sum = sum(get_proper_divisors(num))
		if proper_divisors_sum < num:
			deficient_count += 1
		elif proper_divisors_sum == num:
			perfect_count += 1
		else:
			abundant_count += 1
	return deficient_count,perfect_count,abundant_count
	
	
deficient_count, perfect_count, abundant_count = classify_number(upper_bond)

print("Deficient numbers",deficient_count)   
print("Perfect numbers",perfect_count)   
print("Abundant numbers",abundant_count)   
