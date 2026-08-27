# selenium-login-tests

Автотесты формы авторизации [the-internet.herokuapp.com/login](https://the-internet.herokuapp.com/login)
на `selenium` + `pytest`. Браузер — headless Chrome, поэтому одни и те же тесты
проходят локально и в GitHub Actions.

## Что покрыто

| Тест | Сценарий | Ассерты |
| --- | --- | --- |
| `test_successful_login` | `tomsmith` / `SuperSecretPassword!` | flash-баннер `You logged into a secure area!` с классом `success`, редирект на `/secure`, заголовок `Secure Area`, видимая кнопка `Logout` |
| `test_unsuccessful_login` | `tomsmith` / неверный пароль | flash-баннер `Your password is invalid!` с классом `error`, пользователь остался на `/login`, заголовок `Login Page`, кнопки `Logout` нет |

Оба теста используют фикстуру `driver` из условия задания: headless-Chrome с
`--no-sandbox` и `--disable-dev-shm-usage`, `implicitly_wait(10)` и `driver.quit()`
после теста. Драйвер скачивает Selenium Manager — ставить chromedriver руками не нужно.

## Запуск локально

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -v
```

Нужен установленный Chrome и доступ в интернет — тесты ходят на реальный сайт.

## CI

GitHub Actions — [`.github/workflows/tests.yml`](.github/workflows/tests.yml):
`pytest -v` на каждый push в `main`, на каждый pull request и по кнопке
(`workflow_dispatch`). На `ubuntu-latest` Chrome уже предустановлен.
