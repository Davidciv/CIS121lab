def Mean(numbers):
    return sum(numbers) / len(numbers) if numbers else 0

def Median(numbers):
	    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
 if n == 0:
        return 0
    if n % 2 == 1:
        return sorted_numbers[n // 2]
    else:
        mid1, mid2 = n // 2 - 1, n // 2
        return (sorted_numbers[mid1] + sorted_numbers[mid2]) / 2

