# Lab 13 - Selenium Testing Notes

## 1. Environment
- Python: 3.11
- Selenium: 4.54.0
- Browser: Google Chrome
- Test framework: pytest
- Design pattern: Page Object Model (POM)
- Application: LibraryHub Flask web application

## 2. Explicit Wait Experiment

A one-second artificial delay was added to the API endpoint:
POST /members/<member_id>/borrow

The purpose was to observe how Selenium handles delayed API responses and asynchronous UI updates.

### Experiment A: Without Explicit Wait

The test clicked the Borrow button and immediately checked the available copies.

| Run | Result |
|---|---|
| 1 | Failed |
| 2 | Failed |
| 3 | Failed |
| 4 | Failed |
| 5 | Failed |
| Total | 0/5 passed |

The UI still displayed the previous available-copy value because the API request had not completed when Selenium checked the table.

### Experiment B: With Explicit Wait

The test used Selenium WebDriverWait to wait for:
- The success or error message to appear.
- The available-copy value to reach the expected value.

| Run | Result |
|---|---|
| 1 | Passed |
| 2 | Passed |
| 3 | Passed |
| 4 | Passed |
| 5 | Passed |
| Total | 5/5 passed |

### Conclusion

Explicit waits make UI automation more reliable when API responses and DOM updates are asynchronous. They avoid checking the interface before the expected state is available.

## 3. Automated UI Journeys

Four end-to-end journeys were implemented:

1. Add a book and verify that it appears in the catalog.
2. Borrow a book and verify that available copies decrease.
3. Submit an empty title and verify UI validation without an API call.
4. Borrow the last available copy and verify that another borrowing attempt is blocked.

## 4. Browser Mode Results

| Browser Mode | Passed | Failed |
|---|---:|---:|
| Headed Chrome | 4 | 0 |
| Headless Chrome | 4 | 0 |

All four UI journeys passed in both browser modes.

## 5. Page Object Model

The CatalogPage class was implemented in pages/catalog_page.py.

It provides methods for:
- Opening the catalog.
- Adding books.
- Reading book-row text.
- Reading available copies.
- Waiting for expected copy counts.
- Waiting for UI messages.
- Borrowing books.

## 6. Final Observation

Selenium WebDriver with Page Object Model and explicit waits successfully automated the LibraryHub user journeys in both headed and headless Chrome.
