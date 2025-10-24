'''
Pierre David Akoiblin 
09/13/2024
This program will calculate the taxe rate.
'''

income =int(input("Please enter your income"))
marital_status=input("type you marital statut: single or married ")
print("Your marital status is :", marital_status)
 
#calculate for single tax

if (marital_status == 'single' and 0 <= income <= 11000):
	taxe_rate= income* 0.10
elif  income <= 44725:
	tax_rate = 0.10 * 11000 + 0.12 * (income - 11000)
elif income <= 95375:
     taxe_rate=0.10 * 11000 + 0.12 * (44725 - 11000) + 0.22 * (income - 44725)

print(f'this year you owned {taxe_rate:2f} in taxes.')

#calculate for married tax
if (marital_status == 'married' and 0 <= income <= 22000):
	taxe_rate= income* 0.10
elif  income <= 89450:
	tax_rate = 0.10 * 22000 + 0.12 * (income - 22000)
elif income <= 190750:
     taxe_rate=0.10 * 22000 + 0.12 * (89450 - 22000) + 0.22 * (income - 89450)

print(f'this year you owned {taxe_rate:2f} in taxes.')
