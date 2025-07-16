# Mercado Pago Token Validator

This script validates a list of Mercado Pago access tokens from a CSV file and saves the results to a new CSV file.

## Prerequisites

- Python 3.x
- `requests` library

## Installation

1.  **Install Python:** If you don't have Python installed, download and install it from the official [Python website](https://www.python.org/).
2.  **Install `requests` library:** Open your terminal or command prompt and run the following command:
    ```bash
    pip install requests
    ```

## How to Use

1.  **Prepare your CSV file:**
    - Create a CSV file named `tokens.csv` in the same directory as the `validate_tokens.py` script.
    - The CSV file must have a column named `access_token` that contains the Mercado Pago access tokens. You can have other columns in the file; they will be preserved in the output.
    - Here's an example of how `tokens.csv` should be structured:
      ```csv
      access_token,user_id
      APP_USR-1234-5678-ABCD-EFGH,123
      APP_USR-9876-5432-WXYZ-UVWX,456
      ```

2.  **Run the script:**
    - Open your terminal or command prompt.
    - Navigate to the directory where you saved the `validate_tokens.py` script and your `tokens.csv` file.
    - Run the script using the following command:
      ```bash
      python validate_tokens.py
      ```

3.  **Check the results:**
    - Once the script finishes, it will create a new file named `token_validation_results.csv`.
    - This file will contain all the data from your original `tokens.csv` file, plus a new column named `status`.
    - The `status` column will indicate whether each access token is `valid` or `invalid`.

## Example

If your `tokens.csv` file looks like this:

```csv
access_token,store_name
APP_USR-VALID-TOKEN-EXAMPLE,My Awesome Store
INVALID-TOKEN,My Other Store
```

After running the script, the `token_validation_results.csv` file will look like this:

```csv
access_token,store_name,status
APP_USR-VALID-TOKEN-EXAMPLE,My Awesome Store,valid
INVALID-TOKEN,My Other Store,invalid
```
