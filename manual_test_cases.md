# Manual Test Cases

## Product Search

### TC-01: Search for a valid product

- **Type:** Positive
- **Steps:**
  - Open the `AdNabuTestStore` website.
  - Enter a valid product keyword in the search box.
  - Submit the search.
- **Expected Result:** Products related to the searched keyword should be displayed on the search results page.

### TC-02: Search for a product that does not exist

- **Type:** Negative
- **Steps:**
  - Open the `AdNabuTestStore` website.
  - Enter an invalid product name such as `xyzinvalidproduct123`.
  - Submit the search.
- **Expected Result:** No products should be displayed, and the user should see a proper no-results message.

### TC-03: Search with extra spaces in the keyword

- **Type:** Edge Case
- **Steps:**
  - Open the `AdNabuTestStore` website.
  - Enter a valid product keyword with spaces before and after it.
  - Submit the search.
- **Expected Result:** The search should still work correctly and show relevant products for the keyword.

## Add to Cart

### TC-04: Add an available product to the cart

- **Type:** Positive
- **Steps:**
  - Open any available product from the store.
  - Click the **Add to cart** button.
  - Go to the cart page.
- **Expected Result:** The selected product should be added to the cart with the correct product name, price, quantity, and subtotal.

### TC-05: Add more quantity than available stock

- **Type:** Negative
- **Steps:**
  - Open a product page.
  - Enter a quantity higher than the available stock.
  - Click the **Add to cart** button.
- **Expected Result:** The product should not be added beyond the available stock, and the user should see a clear validation message.

### TC-06: Add a product after selecting a required variant

- **Type:** Edge Case
- **Steps:**
  - Open a product that has required variants, such as size or color.
  - Select a valid variant option.
  - Click the **Add to cart** button.
- **Expected Result:** The selected variant should be added to the cart, and the cart should show the correct variant details.
