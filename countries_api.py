import requests

BASE_URL = "https://restcountries.com/v3.1"

def get_capital_city(name:str) -> str:
    url = f"{BASE_URL}/name/{name}"
    response = requests.get(url)
    return response.json()

if __name__ == "__main__":
    print(get_capital_city("germany"))
