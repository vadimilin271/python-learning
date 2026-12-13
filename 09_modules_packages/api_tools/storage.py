#storage.py: save_json(data, filename) и load_json(filename).
#Ты уже писал такие для задач: используй ту же логику с FileNotFoundError и JSONDecodeError.
import json
def save_json(data, filename):
    try:
        with open(filename,'w',encoding='utf-8') as file:
             json.dump(data, file, indent=4, ensure_ascii=False)
    except FileNotFoundError as e:
        print(f'Возникла ошибка {e}')

def load_json(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (json.JSONDecodeError, FileNotFoundError) as e:
        print(f'Возникла ошибка {e}')
        return None



