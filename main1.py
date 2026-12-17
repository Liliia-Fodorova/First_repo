print("Hello world!")


a = ["Мишка"]

# b = a 
# b.append("кабель")
# print(a)
# print(a is b)

# c = a.copy()
# c.append("Монітор")
# print(a)
# print(a is c)

# d = {"name":"Alice"}
# print(d.get("age"))

# a = {1, 2, 3}; b = {3, 4, 5}
# print(a & b)

# print("hello.jpg".endswith("jpg"))

# print(type((1)).__name__, type((1,)).__name__)

# a = [1, 2]
# b = [1, 2]
# print(a == b, a is b)

# print(sum([True, True, False]))

scores = [87, 92, 75, 92, 100, 64, 87, 75, 92, 58, 91, 64]

unique_scores = set(scores)
def sort_scores(scores):
    return sorted(scores, reverse=True)

print(sort_scores(unique_scores))

result = sort_scores(unique_scores)
expected = [100, 92, 91, 87, 75, 64, 58]

print(result == expected)



scores = [75]
unique_scores = set(scores)
result = sort_scores(unique_scores)
expected = [75]
print(result == expected)



first = ["rock", "jazz", "pop", "rock", "indie", "blues"]
second = ["pop", "metal", "jazz", "classical", "pop"]


x = 2
print(x != 0 and 10 / x > 1)


import random

number = random.randint(0, 100)
print(number)


def demo(a, b=2, *args, c, d=4, **kwargs):
    print(a, b, args, c, d, kwargs)

demo(1, 5, 6, 7, c=3, e=9)

def get_fullname(first_name, last_name, middle_name=""):
    if middle_name: 
       return f"{first_name} {middle_name} {last_name}"
    else:
       return f"{first_name} {last_name}"
    
print(get_fullname("Liliia", "Fodorova"))    