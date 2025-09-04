print("Hej! Hur gammal är du? Du behöver en biljett.")
age = input()
age = int(age)

if age >= 1 and age <= 14:
    print("Du ska ha barnbiljett, det blir 16 kr")

elif age >= 15 and age <= 20:
    print("Du ska ha en ungdomsbiljett, det blir 20 kr")    

elif age >= 21 and age <= 64:
    print("Du ska ha en ordinariebiljett, det blir 27 kr")

elif age >= 65 and age <= 99:
    print("Du ska ha seniorbiljett, det blir 21 kr")    

else:
    print("Du får ingen blijett!")