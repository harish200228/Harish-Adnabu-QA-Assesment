# AdNabu QA — Automated Test

**Scenario:** Search for a product and add it to the cart successfully.

- Store: https://adnabu-store-assignment1.myshopify.com
- Tool: Python + Selenium + pytest

---

## Project Structure

```
adnabu_qa/
├── conftest.py                  # Chrome WebDriver fixture
├── test_add_to_cart.py          # Test scenario
├── requirements.txt
└── pages/
    ├── base_page.py             # Shared driver + WebDriverWait
    ├── password_page.py         # Unlocks password-protected storefront
    ├── search_results_page.py   # Finds and clicks a product by name
    └── product_page.py          # Add to Cart + cart verification
```

---

## Setup

```bash
# 1. Clone the repo
git clone https://github.com/harishelumalaih/adnabu-qa.git
cd adnabu-qa

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt
```

> ChromeDriver is managed automatically — no manual setup needed.

---

## Run the Test

```bash
pytest test_add_to_cart.py -v -s
```

### Expected Output

```
test_add_to_cart.py::test_search_and_add_to_cart
  -> Opened product : 'The Complete Snowboard'
  -> 'The Complete Snowboard' successfully added to the cart [PASS]
PASSED

1 passed in ~70s
```

---

## Run Headlessly

Uncomment this line in `conftest.py`:

```python
# options.add_argument("--headless=new")
```
