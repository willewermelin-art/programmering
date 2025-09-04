print("Hej! Välj vad du vill har från kiosken.")
print("Glass 20 kr")
print("Varmkorv 15 kr")
print("Läsk 15 kr")
print("Godis 10 kr")

item = input()

if item == "glass":
    print("Hur många vill du ha?")

elif item == "varmkorv":
    print("Hur många vill du ha?")

elif item == "läsk":
    print("Hur många vill du ha?") 

elif item == "godis":
    print("Hur många vill du ha?") 

amount = input()
amount = int(amount)
if item == "glass":
    totalcost = (20 * amount)
    print("Det kommer kosta",totalcost,"")

elif item == "varmkorv":
    totalcost = (15 * amount)
    print("Det kommer kosta",totalcost,"") 

elif item == "läsk":
    totalcost = (15 * amount)
    print("Det kommer kosta",totalcost,"")

elif item == "godis":
    totalcost = (10 * amount)
    print("Det kommer kosta",totalcost,"")    