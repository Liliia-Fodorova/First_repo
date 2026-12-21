# ЗАДАЧА2 ЗА ТЕМОЮ №2

def stats(*scores, precision=1):
    if not scores: 
       raise ValueError("У Вас балів не має")

    minimum = min(scores)
    maximum = max(scores)

    average = sum(scores) / len(scores)
    average = round(average, precision)
    return (minimum, maximum, average)
    
print(stats(64, 92, 75, 88))

assert stats(10, 20, 30) == (10, 30, 20.0)

assert stats(10, 20, 40, precision=2) == (10, 40, 23.33)

assert stats(75) == (75, 75, 75.0)

assert stats(90, 90, 90) == (90, 90, 90.0)

assert stats(2, 3, precision=0) == (2, 3, 2.0)

try:
    stats()
except ValueError:
    print("Тест пройдено успішно!")
else:
    raise AssertionError("Очікувався ValueError")



numbers = [64, 92, 75, 88]

assert stats(*numbers) == (64, 92, 79.8)
print("Усі тести пройдено успішно!")



# ЗАДАЧА3 ЗА ТЕМОЮ №2


def area(shape):

    match shape:
        case ("circle", r):
            if not isinstance(r, (int, float)):
                raise ValueError("Радіус повинен бути числом")
            if r < 0:
                raise ValueError("Помилка, радіус не може бути від'ємним")
            result = 3.14159 * r**2
            result = round (result, 2)
            return  result
            # print(r)
        case ("rect", w, h):
            if not isinstance(w,(int, float)) or not isinstance(h, (int, float)):
                raise ValueError("Ширина та висота повинні бути числами")
            if w < 0 or h < 0:
                raise ValueError("Ширина та висота не можуть бути від'ємними")
            result = w * h
            return result
            # print(w,h)    
        case ("square", a):
            if not isinstance(a, (int, float)):
                raise ValueError("Сторона квадрата повинна бути числом")
            if a < 0:
                raise ValueError("Сторона квадрата не може бути від'ємною")
            result = a**2
            return result
            # print(a)    
        case _:
            raise ValueError("Невідома фігура або некоректний опис фігури")  

# print(area(("circle", 2)))
# print(area(("rect", 3, 4.5)))        
# print(area(("square", 5)))
# print(area(("triangle", 3, 4)))

shapes = [
    ("circle", 2),
    ("rect", 3, 4.5),
    ("square", 5),
    ("square", "5"),
    ("triangle", 3, 4),
    ("rect", "3", 4.5),
    ("rect", 3, "4.5"),
    ("rect", -1, 2),
    ("circle",),
    ("circle", "2"),
    ("square", 0)
]
for shape in shapes:
        try:
            print(area(shape))
        except ValueError as error:
            print("Помилка", error)
