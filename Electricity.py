import datetime

print("skriv in start året")
startyear = input()
startyear = int(startyear)
print("skriv in start månad")
startmonth = input()
startmonth = int(startmonth)
print("skriv in start dag")
startday = input()
startday = int(startday)
print("skriv in slut året")
endyear = input()
endyear = int(endyear)
print("skriv in slut månad")
endmonth = input()
endmonth = int(endmonth)
print("skriv in slut dag")
endday = input()
endday = int(endday)
print("skriv in elmätarens startvärde")
startamount = input()
startamount = int(startamount)
print("skriv in elmätarens slutvärde")
endamount = input()
endamount = int(endamount)
print("skriv in dagsavgiften")
dailycost = input()
dailycost = int(dailycost)
print("skriv in kw/h priset")
kwprice = input()
kwprice = float(kwprice)


start_date = datetime.datetime(startyear, startmonth, startday)
end_date = datetime.datetime(endyear, endmonth, endday)

date_diff = (end_date - start_date).days

power_diff = (endamount - startamount)

answer = (date_diff * dailycost + power_diff * kwprice) * 1.25

kwamount = (endamount - startamount)
print("",answer,"kr")
print("Dagar:",date_diff,"")
print("konsumerad ström:",kwamount,"kw")
print("Formula: pris = (dagar * dagsavgift + konsumerad ström * strömpris) * moms")
