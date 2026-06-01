'''Pizza sizes and base prices:
Small pizza: $8
Large pizza: $12
Toppings: $1 for each additional topping
Delivery fee:
$2 for the first 5 miles
$1 for each additional mile'''
#define variables using inputs from user
size = input('Small or large pie? ').lower()
toppings = int(input('How many toppings? '))
distance = int(input('How far, in miles, for the delivery? '))
total_cost = 0
#since toppings are $1, we can add this variable without further calcs to the total_cost
total_cost += toppings
#add small or large pricing 
if size == "small":
    total_cost += 8
else:
    total_cost += 12
#calculate distance
if distance <= 5:
    total_cost += 2
else:
    total_cost += 2 + (distance - 5)
#print final total cost
print(total_cost)