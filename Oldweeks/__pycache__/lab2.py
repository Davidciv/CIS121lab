'''
pierre david
9/6/24
This program will calaculate age in dog years.
 '''
 
human_age= float(input('Enter human age'))
dog_age=human_age*7

print(f"The age in dog year is {dog_age:.2f}")

dog_years=int(dog_age)
remaining_years= dog_age-dog_years
dog_months=int(remaining_years*12)
dog_days=int((remaining_years*12- dog_months)*30)
print(f"the age of dog year is{dog_years:.2f} years {dog_months:.2f} months {dog_days:.2f} days")


human_age= float(input('Enter human age'))
cat_age = human_age / 9
print(f"The age in cat year is {cat_age:.2f}")

cat_years = int(cat_age)
cat_months = int((cat_age - cat_years) * 12)
cat_days = int((((cat_age - cat_years) * 12) - cat_months) * 30)
print(f"Cat age: {cat_years:2f} years, {cat_months:2f} months, {cat_days:2f} days")


human_age= float(input('Enter human age'))
horse_age = 3* ((human_age**2 - 47) / 7) + 12
print(f"The age in horse year is {horse_age:.2f}")
horse_years = int(horse_age)
horse_months = int((horse_age - horse_years) * 12)
horse_days = int((((horse_age - horse_years) * 12) - horse_months) * 30)
print(f"horse age: {horse_years:.2f} years, {horse_months:.2f} months, {horse_days:.2f} days")

