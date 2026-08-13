def money_spent_on_food(total_bill, tip_percentage):
    total= total_bill*(1 + 0.01 * tip_percentage)
    total= round(total, 2)
    print(f"please pay ${total}")
money_spent_on_food(50, 50)
#activity 2
def cube(number):
    return number*number*number
def divisible_by_3(number):
    if number % 3 == 0:
        return cube(number)
    else:
        return False
print(divisible_by_3(315))
print(divisible_by_3(316))
#activity 3
def factorial(x):
    if x == 0 or x ==1:
        return 1
    else:
        return x*factorial(x-1)
print (factorial.__doc__)
print(factorial(5))