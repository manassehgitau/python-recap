kenya = ("Nairobi", -1.28, 36.81)
print(kenya) 
print(type(kenya))

# immutable - cannot change the value of individual items after assignment/creation of tuple
# kenya[0] = 'Machakos'

print("latitude: ", kenya[1])
for details in kenya:
    print(details)
    print(type(details))
