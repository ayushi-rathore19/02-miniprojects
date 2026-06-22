# rent ,food,bill ,person , out 

rent = int(input("enter  your flat rent :"))
food = int(input("enter  your amount of food :")) 
eletricity_bill =  int(input("enter  your total eletricity bill :"))
charge_unit =  int(input("enter  your charger bill = "))
persons =  int(input("enter the number of person in your flat : "))

total_bill = eletricity_bill*charge_unit

output = (rent + food + total_bill)//persons

print("each person :",output)