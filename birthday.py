from datetime import datetime,date
while True:
    try:
        birth_date = input("Doğum tarixini daxil edin (GG.AA.IIII): ")
        birth_date = datetime.strptime(birth_date, "%d.%m.%Y")
        break
    except ValueError:
        print("Yanlış format. Lütfen təkrar cəhd edin.")
date=date.today()
age =date.year-birth_date.year
if (date.month, date.day)<(birth_date.month, birth_date.day):
    age -= 1
print("Yaş:", age)