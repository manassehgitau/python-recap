# creating a list
# lists are 0 indexed not use 1 but use 0
stops = ['Kencom', 'Ngara', 'Pangani', 'Kasarani']
#           0           1       2           3
print(stops)
print(stops[0])
print(stops[1])
print(stops[3])
print(stops[-1])

members = ['Manasseh', 25, 65.45, True] #str, int, float, bool
print(members)

town = 'Kisumu'
print(type(town))
town_list = list(town)
print(town_list)
print(type(town_list))

range_of_numbers = list(range(1, 7))
print(range_of_numbers)
print(type(range_of_numbers))
range_of_numbers[-1] = 20 # mutability
print(range_of_numbers)

empty_basket = []
print(empty_basket)
empty_basket.append('bread')
print(empty_basket)

basket = ['milk', 'rice', 'sugar']
print(basket)
basket.append('bread')
print(basket)

basket.insert(0, 'eggs')
print(basket)

basket.insert(3, 'maize flour')
print(basket)

basket.remove('rice')
print(basket)

basket.pop()
print(basket)

del basket[2]
print(basket)

# basket.clear()
# print(basket)



marks = [72, 45, 98, 86, 78]
print(marks)
print("data type: ",  type(marks))


total = 0
for mark in marks:
    total += mark

print(total)

for item in basket:
    print(item)
    print(type(item))


phone = "0712 345 678"
digit_count = 0

for character in phone:
    if character.isdigit():
        digit_count += 1

print(f"{phone!r} contains {digit_count} digits.")


total_number = 0
# 1, ..., 10 = total numbers in between 

for num in range (1, 11):
    total_number += num

print(total_number)

prices = [65, 60, 189.5, 195]
with_vat = [round(price * 1.16, 3) for price in prices]
print(with_vat)

# with_vat = []
# for price in prices:
#     with_vat.append(round(price * 1.16, 2))

# print(with_vat)
