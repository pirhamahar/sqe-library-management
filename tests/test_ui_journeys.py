import os
import threading

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from werkzeug.serving import make_server

from webapp.app import create_web_app
from pages.catalog_page import CatalogPage


@pytest.fixture
def live_server():
    app = create_web_app()
    server = make_server("127.0.0.1", 0, app)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()

    CatalogPage.URL = f"http://127.0.0.1:{server.server_port}/"

    yield

    server.shutdown()
    thread.join()


@pytest.fixture
def driver():
    options = Options()

    if os.getenv("HEADLESS", "0") == "1":
        options.add_argument("--headless=new")

    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-gpu")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-extensions")
    options.add_argument("--no-first-run")
    options.add_argument("--disable-background-networking")

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def catalog(driver, live_server):
    return CatalogPage(driver).open()


def test_add_book_appears_in_catalog(catalog, driver):
    isbn = "9781234567890"

    catalog.add_book("Python Basics", isbn, "John Smith", 2)

    assert "Python Basics" in catalog.book_row_text(isbn)
    assert catalog.get_available_copies_display(isbn) == 2


def test_borrow_book_reduces_available_copies(catalog):
    isbn = "9781234567891"

    catalog.add_book("Java Basics", isbn, "Jane Smith", 2)
    catalog.borrow_book(isbn)

    catalog.wait_for_message("Book borrowed successfully.")
    assert catalog.wait_for_available_copies(isbn, 1) == 1
    
def test_empty_title_shows_validation_without_api_call(catalog, driver):
    catalog.add_book("Valid Book", "9781234567892", "Test Author", 1)

    driver.find_element(*catalog.TITLE_INPUT).clear()
    driver.find_element(*catalog.ISBN_INPUT).send_keys("9781234567893")
    driver.find_element(*catalog.AUTHOR_INPUT).send_keys("Another Author")
    driver.find_element(*catalog.COPIES_INPUT).send_keys("1")

    calls_before = driver.execute_script("return window.__apiCallCount;")
    driver.find_element(*catalog.ADD_BUTTON).click()

    assert catalog.message_text() == "Please fill in all book fields."
    calls_after = driver.execute_script("return window.__apiCallCount;")

    assert calls_after == calls_before
    assert "9781234567893" not in driver.page_source


def test_borrow_last_copy_then_block_second_attempt(catalog):
    isbn = "9781234567894"

    catalog.add_book("Last Copy Book", isbn, "Test Author", 1)

    catalog.borrow_book(isbn)

    catalog.wait_for_message("Book borrowed successfully.")
    assert catalog.wait_for_available_copies(isbn, 0) == 0

    catalog.borrow_book(isbn)

    catalog.wait_for_message("No copies available")
    assert catalog.get_available_copies_display(isbn) == 0
