import random
print(random.randint(1,6))
print(random.random())
print(random.randrange(1,10))

rakhis = ["designed","home_made","silver_rakhi","thread"]
print(random.choice(rakhis))
print(random.choices(rakhis,k=3))