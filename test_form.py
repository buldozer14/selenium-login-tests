"""
Автотесты формы авторизации https://the-internet.herokuapp.com/login

Покрыты оба сценария из задания:
  * успешный вход под tomsmith / SuperSecretPassword!
  * неуспешный вход с неверным паролем

Браузер поднимается фикстурой ``driver`` в headless-режиме, поэтому тесты
одинаково работают локально и на раннере GitHub Actions.
"""

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

LOGIN_URL = "https://the-internet.herokuapp.com/login"

# Тестовые данные из условия задания.
VALID_USERNAME = "tomsmith"
VALID_PASSWORD = "SuperSecretPassword!"
INVALID_PASSWORD = "WrongPassword123"


@pytest.fixture
def driver():
    """Headless Chrome на время одного теста.

    Selenium Manager сам скачивает подходящий chromedriver, отдельная
    установка драйвера не нужна.
    """
    # Selenium Manager will auto-download the appropriate driver
    options = Options()
    options.add_argument("--headless")  # run without UI
    options.add_argument("--no-sandbox")  # required in many CI environments
    # overcome limited /dev/shm size on Linux
    options.add_argument("--disable-dev-shm-usage")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(10)
    yield driver
    driver.quit()


def login(driver, username, password):
    """Открывает форму, заполняет её и нажимает кнопку Login."""
    driver.get(LOGIN_URL)
    driver.find_element(By.ID, "username").send_keys(username)
    driver.find_element(By.ID, "password").send_keys(password)
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()


def test_successful_login(driver):
    """Верные логин и пароль пускают в защищённую зону."""
    login(driver, VALID_USERNAME, VALID_PASSWORD)

    # Сообщение об успехе — зелёный flash-баннер над содержимым страницы.
    flash = driver.find_element(By.ID, "flash")

    assert "You logged into a secure area!" in flash.text
    assert "success" in flash.get_attribute("class")
    # Пользователь переброшен со страницы логина в /secure...
    assert driver.current_url.endswith("/secure")
    # ...где появляется заголовок и кнопка выхода.
    assert driver.find_element(By.TAG_NAME, "h2").text == "Secure Area"
    assert driver.find_element(By.LINK_TEXT, "Logout").is_displayed()


def test_unsuccessful_login(driver):
    """Неверный пароль не пускает дальше формы логина."""
    login(driver, VALID_USERNAME, INVALID_PASSWORD)

    # Сообщение об ошибке — красный flash-баннер с текстом про пароль.
    flash = driver.find_element(By.ID, "flash")

    assert "Your password is invalid!" in flash.text
    assert "error" in flash.get_attribute("class")
    # Пользователь остался на странице логина, входа в /secure не произошло.
    assert driver.current_url.endswith("/login")
    assert driver.find_element(By.TAG_NAME, "h2").text == "Login Page"
    assert driver.find_elements(By.LINK_TEXT, "Logout") == []
