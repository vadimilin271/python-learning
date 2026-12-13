#report.py: get_cities(users) возвращает отсортированный список уникальных городов (в каждой записи есть вложенный словарь address с ключом city).
#emails_by_domain(users) возвращает словарь {домен: сколько раз встречается} (подсказка: email.split("@")).
def get_cities(users):
    cities = set()
    for user in users:
       cities.add(user['address']['city'])
    return sorted(cities)

def emails_by_domain(users):
    domains = {}
    for user in users:
        email = user['email']
        domain = email.split("@")[1]
        domains[domain] = domains.get(domain, 0) + 1
    return domains