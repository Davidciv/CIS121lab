'''
upper_bond = int(input("Enter the upper bound"))

deficient_number=0
perfect_number=0
abundant_number=0
def classify_number(upper_bond):

	for num in range(1,upper_bond + 1):
		divisors_sum = sum(get_proper_divisors(num))
	if proper_divisors_sum < num:
		deficient_count += 1
	elif proper_divisors_sum == num:
		perfect_count += 1
	else:
		abundant_count += 1
	return deficient_count,perfect_count,abundant_count

'''

def is_palindrome(input_string):
	
    
    cleaned_string = input_string.replace(" ", "").lower()
    
    if cleaned_string == cleaned_string[::-1]:
        return f"palindrome: {input_string}"
    else:
        return f"not a palindrome: {input_string}"

if __name__ == "__main__":
    input_string = input()
    result = is_palindrome(input_string)
print(result)
