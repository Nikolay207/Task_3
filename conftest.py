import pytest
from selenium import webdriver
import uuid
import requests
import urls

@pytest.fixture(params=["chrome", "firefox"])
def driver(request):
    if request.param == "chrome":
        driver = webdriver.Chrome()
    else:
        driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()

@pytest.fixture
def user():
    email = f"test_{uuid.uuid4().hex[:8]}@yandex.ru"
    password = "password123"
    name = "TestUser"
    payload = {"email": email, "password": password, "name": name}
    response = requests.post(urls.REGISTER, json=payload)
    token = response.json().get("accessToken")
    yield {"email": email, "password": password, "name": name}
    if token:
        requests.delete(urls.USER, headers={"Authorization": token})

@pytest.fixture
def user_with_order(user):
    login_data = {"email": user["email"], "password": user["password"]}
    resp = requests.post(urls.LOGIN, json=login_data)
    token = resp.json().get("accessToken")
    ingredients_resp = requests.get(urls.INGREDIENTS)
    ingredients = ingredients_resp.json().get("data", [])
    ingredient_id = ingredients[0]["_id"]
    order_data = {"ingredients": [ingredient_id]}
    headers = {"Authorization": token, "Content-Type": "application/json"}
    requests.post(urls.ORDERS, json=order_data, headers=headers)
    return user