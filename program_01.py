people = [
    {'name': 'siddarth', 'age': 26},
    {'name': 'Moghan', 'age': 16},
    {'name': 'sugumaran', 'age': 37},
    {'name': 'Harini', 'age': 14},
    {'name': 'surya', 'age': 24}
]

adults = list(filter(lambda person: person['age'] >= 18, people))

adult_names = list(map(lambda person: person['name'], adults))

print("Adults:", adults)
print("Adult names:", adult_names)
