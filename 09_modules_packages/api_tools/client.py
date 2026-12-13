#client.py: fetch_users() делает запрос к https://jsonplaceholder.typicode.com/users с timeout=10,
#вызывает raise_for_status(), возвращает response.json().
import requests
def fetch_users():
    try:
        response = requests.get('https://jsonplaceholder.typicode.com/users',timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"вышла ошибка {e}")
        return []