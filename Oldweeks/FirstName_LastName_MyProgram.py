'''
from Piere_Stats import Mean, Median

def get_data(filename):
    apple_data = []
    with open(filename, 'r') as file:
        for line in file:
            parts = line.split() 
            if len(parts) >= 3:  
                fruit_type = parts[1].lower()
                amount_eaten = int(parts[2])
                if fruit_type == 'apple':
                    apple_data.append(amount_eaten)
    return apple_data

def write_output(filename, mean, median):
    with open(filename, 'w') as file:
        file.write(f'Mean number of apples eaten: {mean}\n')
        file.write(f'Median number of apples eaten: {median}\n')

def process_data(file_name):
	
    get_data(file_name)  # Modify with your actual file path
    mean_apples = Mean(apple_data)
    median_apples = Median(apple_data)
    write_output('FirstName_LastName_Output.txt', mean_apples, median_apples)
    write_output('FirstName_LastName_Output.txt', mean_banana, median_banana)
    write_output('FirstName_LastName_Output.txt', mean_strawberry, median_strawberry)

apple_data = []
banana_data = []
strawberry_data = []
'''
lyst=[0]*101
for i in range (0,101):
	lyst[i]=7
print(lyst)
