'''
Pierre David Akoiblin 
01/31/2024
This program will calculate the taxe rate.
'''

income =int(input("Please enter your income"))
marital_status=input("type you marital statut: single or married ")
print("Your marital status is :", marital_status)
 
	  
if marital_status == 'single':
	if 0 <= income <= 11000:
		taxe_rate= income* 0.10
	elif  income <= 44725:
		tax_rate = 0.10 * 11000 + 0.12 * (income - 11000)
	elif income <= 95375:
		 taxe_rate=0.10 * 11000 + 0.12 * (44725 - 11000) + 0.22 * (income - 44725)
	else:
		 print('invalid')
		 taxe_owed=0    

if marital_status == 'married':
	if 0 <= income <= 22000:
		taxe_rate= income* 0.10
	elif  income <= 89450:
		tax_rate = 0.10 * 22000 + 0.12 * (income - 22000)
	elif income <= 190750:
		 taxe_rate=0.10 * 22000 + 0.12 * (89450 - 22000) + 0.22 * (income - 89450)
	else:
		 print('invalid')
		 taxe_owed=0  
	  
print(f'this year you owned {taxe_rate:.2f} in taxes.')    


