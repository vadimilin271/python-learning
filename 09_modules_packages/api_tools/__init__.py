#Через __init__.py сделай так, чтобы все пять функций импортировались как from api_tools import fetch_users, ....
from api_tools.client import fetch_users
from api_tools.storage import save_json,load_json
from api_tools.report import get_cities,emails_by_domain