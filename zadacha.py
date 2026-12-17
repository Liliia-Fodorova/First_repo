# first = ["rock", "jazz", "pop", "rock", "indie", "blues"]
# second = ["pop", "metal", "jazz", "classical", "pop"]

first = ["rock", "jazz"]
second = ["pop", "metal"]


first_set = set(first)
second_set = set(second)

print(first_set)
print(second_set)

common_genres = (first_set & second_set)
print(common_genres)


only_first = (first_set - second_set)
print(only_first)

all_genres = first_set | second_set
print(all_genres)


total_genres = len(all_genres)
print(total_genres)


sorted_common = sorted(common_genres)
sorted_only_first = sorted(only_first)


print(sorted_common)
print(sorted_only_first)

expected_common = []
expected_only_first = ["jazz", "rock"]
expected_total = 4


# expected_common = ['jazz', 'pop']
# expected_only_first = ['blues', 'indie', 'rock']
# expected_total = 7


print(sorted_common == expected_common)
print(sorted_only_first == expected_only_first)
print(total_genres == expected_total)


first = ["Rock", "Jazz"]
second = ["Pop", "jazz"]

normalized_first = first[1].strip().lower()
normalized_second = second[1].strip().lower()

print(normalized_first == normalized_second)