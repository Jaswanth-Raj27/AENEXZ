# Question 1
units = int(input("Enter units: "))

if units <= 100:
    bill = units * 5
elif units <= 200:
    bill = (100 * 5) + (units - 100) * 7
else:
    bill = (100 * 5) + (100 * 7) + (units - 200) * 10

print("Electricity Bill =", bill)

# Question 2
amount = float(input("\nEnter purchase amount: "))

if amount >= 5000:
    discount = amount * 0.20
elif amount >= 2000:
    discount = amount * 0.10
else:
    discount = 0

print("Original Amount =", amount)
print("Discount Amount =", discount)
print("Final Amount =", amount - discount)

# Question 3
age = int(input("\nEnter age: "))
salary = float(input("Enter salary: "))
credit = int(input("Enter credit score: "))

if 21 <= age <= 60 and salary >= 30000:
    if credit >= 750:
        print("Approved")
    elif credit >= 650:
        print("Approved with Guarantor")
    else:
        print("Rejected")
else:
    print("Rejected")