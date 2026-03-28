# Pizza size (small or large)
pizza_size = "small" or "large"

pizza_size_input = input("Pizza size (small or large): ")

small_base_cost = 8
larger_base_cost = 12

if pizza_size_input == "small":
    print(f"{pizza_size_input} costs {small_base_cost}")
else:
    print(f"{pizza_size_input} costs {larger_base_cost}")

number_of_toppings = int(input("Number of pizza toppings: "))

delivery_distance = int(input("Delivery distance: "))

default_topping_charge = 1 

topping_cost = number_of_toppings * default_topping_charge

def delivery_cost(distance: int):
    if distance <= 5:
        return 2
    else:
        return 2 + (distance - 5) * 1

total_cost = 0
topping_and_delivery_costs = topping_cost + delivery_cost(delivery_distance)

if pizza_size_input == "small":
    total_cost = small_base_cost + topping_and_delivery_costs
else:
    total_cost = larger_base_cost + topping_and_delivery_costs

print(f"The total cost of {pizza_size_input} pizza size is {total_cost} including topping and delivery cost")


