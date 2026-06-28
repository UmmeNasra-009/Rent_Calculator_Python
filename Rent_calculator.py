## inputs we need from the users
#  Total rent
#  Total food ordered for snacking
#  Electricity units spend
#  Charge per rent
# persons living in room

## output
#  Total amount you've to pay is


rent = int(input("enter your hostel/flat rent = "))
food = int(input("Enter the amount of food ordered = "))
electricity_spend = int(input("Enter the total of electicity spend = "))
charge_per_unit = int(input("enter the charge per unit = "))
persons = int(input("enter the person number living in room = "))

total_bill = electricity_spend * charge_per_unit
total_amount = (rent+food+total_bill)//persons
print("the total amount pay everyone is",total_amount)