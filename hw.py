from functools import reduce

people = [
    {"name": "Анна", "age": 19, "hobby": "рисование", "salary": 40000},
    {"name": "Илья", "age": 32, "hobby": "спорт", "salary": 85000},
    {"name": "Катя", "age": 24, "hobby": "фото", "salary": 60000},
    {"name": "Даня", "age": 17, "hobby": "игры", "salary": 0},
    {"name": "Олег", "age": 45, "hobby": "рыбалка", "salary": 120000},
    {"name": "Вика", "age": 28, "hobby": "чтение", "salary": 70000}
]

print('part 1')
print(list(filter(lambda p: p['age'] > 25, people)))
print(list(map(lambda p: p['hobby'][0] == 'р', people)))
print(list(filter(lambda p: p['salary'] > 50000, people)))

print('part 2')
print(list(map(lambda p: p['name'], people)))
print(list(map(lambda person: {**person, "salary": round(person["salary"] * 1.1)},people)))
print(list(map(lambda p: p['name'] + ': ' + str(p['age']), people)))

print('part 3')
print(reduce(lambda acc, person: acc + person['salary'], people, 0))
print(reduce(lambda acc, person: acc + person["age"], people, 0) / len(people))
print(reduce(lambda acc, person: person if person["salary"] > acc["salary"] else acc, people))

print('part 4')
print(sorted(people, key=lambda x: x['age']))
print(sorted(people, key=lambda x: len(x['hobby'])))
print(list(map(lambda x: (x['name'], len(x['name'])), people)))