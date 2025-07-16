import csv
import requests

def validate_tokens(input_csv, output_csv):
    """
    Reads access tokens from an input CSV file, validates them using the Mercado Pago API,
    and writes the results to an output CSV file.

    Args:
        input_csv (str): The path to the input CSV file containing the access tokens.
        output_csv (str): The path to the output CSV file to store the validation results.
    """
    with open(input_csv, 'r') as infile, open(output_csv, 'w', newline='') as outfile:
        reader = csv.DictReader(infile)
        fieldnames = reader.fieldnames + ['status']
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for row in reader:
            access_token = row.get('access_token')
            if not access_token:
                row['status'] = 'missing_token'
                writer.writerow(row)
                continue

            headers = {
                'Authorization': f'Bearer {access_token}'
            }
            response = requests.get('https://api.mercadopago.com/users/me', headers=headers)

            if response.status_code == 200:
                row['status'] = 'valid'
            else:
                row['status'] = 'invalid'

            writer.writerow(row)

if __name__ == '__main__':
    # Create a dummy tokens.csv for testing
    with open('tokens.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['access_token', 'other_data'])
        writer.writerow(['APP_USR-1234-5678-ABCD-EFGH', 'some_value'])
        writer.writerow(['invalid-token', 'another_value'])

    validate_tokens('tokens.csv', 'token_validation_results.csv')
    print("Token validation complete. Results saved to token_validation_results.csv")
