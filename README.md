# AdNabu QA Assignment

This project contains my submission for the AdNabu QA Engineer assignment for the AdNabuTestStore e-commerce application.

Store URL: https://adnabu-store-assignment1.myshopify.com/

I have included manual test cases for Product Search and Add to Cart, along with one automated Selenium test that searches for a product and adds it to the cart successfully.

## What Is Included

- Manual test cases are added in manual_test_cases.md
- Selenium automation using Python and Pytest
- Page Object based structure to keep the code readable
- JUnit XML test report generated through Pytest

## Tools Used

- Python 3.10 or above
- Selenium 4
- Pytest
- python-dotenv

## Folder Structure

- manual_test_cases.md - Manual test cases
- pages - Page object files
- tests - Automated test file and Pytest setup
- reports - Test report output folder
- test_config.env - Test configuration file
- pytest.ini - Pytest configuration
- requirements.txt - Python dependencies

## Setup Instructions

1. Clone this repository.

2. Create a virtual environment.

```bash
python -m venv .venv
```

3. Activate the virtual environment.

For Windows:

```bash
.venv\Scripts\activate
```

For macOS/Linux:

```bash
source .venv/bin/activate
```

4. Install the required packages.

```bash
pip install -r requirements.txt
```

5. Check the test configuration.

The store URL and password are already added in test_config.env.

```bash
STORE_URL=https://adnabu-store-assignment1.myshopify.com/
STORE_PASSWORD=AdNabuQA
PRODUCT_QUERY=snowboard
HEADLESS=true
```

PRODUCT_QUERY should be a product keyword that is available in the test store.

## How to Run the Test

Run the test with:

```bash
pytest
```

Pytest will execute the automated scenario and create the report here:

```text
reports/junit-report.xml
```

To run the test with more detailed output:

```bash
pytest -v
```

To run the browser in visible mode, set HEADLESS=false.

For Windows PowerShell:

```powershell
$env:HEADLESS="false"
pytest
```

## Automated Scenario

The automated test covers this flow:

1. Open the store.
2. Enter the store password if the password page is displayed.
3. Search for an available product.
4. Open the first product from the search results.
5. Add the product to the cart.
6. Verify that the cart has at least one product.

I used explicit waits in the automation and avoided hardcoded sleeps.
