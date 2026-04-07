#rent calculator

#total rent
#total food ordered
#eletricity unit spend
#charge per unit


##output
#total amount you have to pay
rent = int(input("enter your flat/hostel rent :"))
food = int(input("enter the amount of food odered :"))
electricity_spend = int(input("enter the total of electricity unit :"))
charge_per_unit = int(input("enter the current charge per unit : "))
person = int(input("enter the number of persons living in the flat :"))


amount =( rent + food + electricity_spend*charge_per_unit)/person
print("total amount paid by each person is :" ,amount)


