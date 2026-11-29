from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CatalogPage:
    URL = "http://127.0.0.1:5000/"

    TITLE_INPUT = (By.ID, "title-input")
    ISBN_INPUT = (By.ID, "isbn-input")
    AUTHOR_INPUT = (By.ID, "author-input")
    COPIES_INPUT = (By.ID, "copies-input")
    ADD_BUTTON = (By.ID, "add-btn")
    MEMBER_INPUT = (By.ID, "member-id-input")
    MESSAGE = (By.ID, "message")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(
            EC.visibility_of_element_located(self.TITLE_INPUT)
        )
        return self

    def add_book(self, title, isbn, author, copies):
        self.wait.until(
            EC.visibility_of_element_located(self.TITLE_INPUT)
        ).clear()
        self.driver.find_element(*self.TITLE_INPUT).send_keys(title)

        self.driver.find_element(*self.ISBN_INPUT).clear()
        self.driver.find_element(*self.ISBN_INPUT).send_keys(isbn)

        self.driver.find_element(*self.AUTHOR_INPUT).clear()
        self.driver.find_element(*self.AUTHOR_INPUT).send_keys(author)

        self.driver.find_element(*self.COPIES_INPUT).clear()
        self.driver.find_element(*self.COPIES_INPUT).send_keys(str(copies))

        self.driver.find_element(*self.ADD_BUTTON).click()

        self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, f"row-{isbn}")
            )
        )

    def book_row_text(self, isbn):
        row = self.wait.until(
            EC.visibility_of_element_located(
                (By.ID, f"row-{isbn}")
            )
        )
        return row.text

    def get_available_copies_display(self, isbn):
        locator = (By.ID, f"available-copies-{isbn}")
        element = self.wait.until(
            EC.visibility_of_element_located(locator)
        )
        return int(element.text)

    def wait_for_available_copies(self, isbn, expected_copies):
        locator = (By.ID, f"available-copies-{isbn}")

        self.wait.until(
            lambda driver: driver.find_element(*locator).text
            == str(expected_copies)
        )

        return self.get_available_copies_display(isbn)

    def borrow_book(self, isbn):
        button = (By.ID, f"borrow-{isbn}")
        self.wait.until(
            EC.element_to_be_clickable(button)
        ).click()

    def wait_for_message(self, expected_text):
        self.wait.until(
            lambda driver: driver.find_element(*self.MESSAGE).text
            == expected_text
        )
        return expected_text

    def message_text(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.MESSAGE)
        ).text

