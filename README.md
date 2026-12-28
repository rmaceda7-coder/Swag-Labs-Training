# Swag Labs Tests

![Tests](https://github.com/rmaceda7-coder/Swag-Labs-Training/actions/workflows/tests.yml/badge.svg)

Automated UI tests for [Swag Labs](https://www.saucedemo.com), a public demo store.
I built this project to practice test automation with Python, pytest and Playwright.

## What it tests

- **Login:** valid user, wrong password, locked user, empty fields and a slow user
- **Cart:** adding a product, removing it and checking the cart contents

## Project structure

- `swag_labs/pages/`: page objects with the locators and actions of each page
- `swag_labs/tests/`: the tests and their assertions
- `swag_labs/tests/conftest.py`: shared fixture that opens the login page
- `basic/`: earlier TypeScript exercises, not part of this suite

## How to run it

```bash
git clone https://github.com/rmaceda7-coder/Swag-Labs-Training.git
cd Swag-Labs-Training
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest swag_labs -v
```

## CI

GitHub Actions runs the tests on every pull request and every push to `main`.
If a test fails, its Playwright trace is saved for debugging.

## Design decisions

- **Assertions stay in the tests.** Page objects only know how to use a page.
  Each test decides what is correct, so `login()` works for both valid and
  rejected logins.
- **Rejected logins use `parametrize`.** They share the same steps and change
  only the data and the error message. The valid login is a separate test
  because it checks the products page.
- **Longer timeout only for the slow user.** That user has an intentional
  5-second delay, so one check waits up to 15 seconds. It continues as soon as
  the page is ready, unlike a fixed `sleep`, and other tests still detect slow
  pages.