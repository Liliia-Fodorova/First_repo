# ЗАДАНИЕ №3 С ТЕМЫ 1

playlist = [
    {"title": "Ранкова кава", "artist": "Nova", "plays": 340},
    {"title": "Вечірній трамвай", "artist": "Orbit", "plays": 125},
    {"title": "Сіль", "artist": "Kalyna Beat", "plays": 410},
    {"title": "Північ", "artist": "Nova", "plays": 95},
    {"title": "Хвилі", "artist": "Mira", "plays": 280},
    {"title": "Дорога", "artist": "Orbit", "plays": 390},
    {"title": "Тиша", "artist": "Mira", "plays": 60},
    {"title": "Жовтень", "artist": "Dnipro Sound", "plays": 150},
]

playlist.append({
    "title": "Нова пісня",
    "artist": "Nova",
    "plays": 80
})

artist_plays = {}

for song in playlist:
    artist = song["artist"]
    plays = song["plays"]

    if artist in artist_plays:
        artist_plays[artist] += plays 
    else:
        artist_plays[artist] = plays       

# print(list(artist_plays.items()))
    
sorted_artists = sorted(
    artist_plays.items(),
    key=lambda item: item[1], 
    reverse=True
    )

# print(sorted_artists)

top_three = sorted_artists[:3]

# print(top_three)

for number, (artist, plays) in enumerate(top_three, start=1):

    print(f"{number} {artist:<12} {plays:>6}")    

total_plays = sum(artist_plays.values())

total_playlist = 0 

for song in playlist:
    total_playlist += song["plays"]

print(total_plays)
print(total_playlist)
print(total_plays == total_playlist)







# ЗАДАНИЕ №1 С ТЕМЫ 2    

comments = [
    "Гарний день",
    "Це spam",
    None,
    "",
    "   ",
    "SPAM реклама",
    "Дякую за допомогу"
]

def moderate(comments, *, banned):
    passed = 0
    blocked = 0

    normalized_banned = set()

    for word in banned:
        normalized_banned.add(word.lower())
       

    for comment in comments:
       if comment is None or  comment.strip() == "":
          continue 
 

       words = comment.lower().split()
       common = set(words) & normalized_banned
    
       if common: 
           blocked += 1
       else:
           passed += 1
    return {"пропущено": passed, "заблоковано": blocked}

banned  = {"SPAM", "РЕКЛАМА"}
result = moderate(comments, banned=banned)
print(result)

expected = {"пропущено": 2, "заблоковано": 2}
assert result == expected, "Помилка модерації"
print("Перевірка пройдена")

try:
    moderate(comments, banned)
except TypeError:
    print("Перевірку TypeError пройдено")
else:
    raise AssertionError("Очікувався TypeError")       



assert moderate([], banned={"spam"}) == {"пропущено": 0, "заблоковано": 0}, "Порожній список"


assert moderate([None, "", "   "], banned={"spam"}) == {
    "пропущено": 0,
    "заблоковано": 0
},  "Порожні коментарі"


assert moderate(["SPAM", "Привіт"], banned=set()) == {
    "пропущено": 2,
    "заблоковано": 0
}, "Порожня множина заборонених слів"


assert moderate(["spam SPAM spam"], banned={"SpAm"}) == {
    "пропущено": 0,
    "заблоковано": 1
}, "Повторення слів та різний регістр"


assert moderate(["Це spam!", "spam"], banned={"spam"}) == {
    "пропущено": 1,
    "заблоковано": 1
}, "Розділові знаки"
print("Усі граничні тести пройдено успішно!")