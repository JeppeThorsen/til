import requests
import json

def main():
    user_input()

def data_pull(from_currency: str, to_currency: str) -> dict:
    print('Pulling data...')
    endpoint = f'https://cdn.jsdelivr.net/npm/@fawazahmed0/currency-api@latest/v1/currencies/{from_currency}.json'
    response = requests.get(endpoint)
    currencies = json.loads(response.text) # convert json to dict
    return currencies


def user_input() -> None:
    while True:

        try:
            from_currency = input('Please input a currency to convert from: ')
            to_currency = input('Please input a currency to convert to: ')

            currencies = data_pull(from_currency, to_currency) # dictionary with currency data

            to_rate = currencies[from_currency][to_currency]

            amount_to_convert = float(input('Enter amount to convert: '))

            amount_converted = amount_to_convert * to_rate

            print(f'{amount_to_convert} {from_currency} converts to {amount_converted} {to_currency}.')


        except ValueError as val_err:
            print(f'{val_err} Input type invalid.\nPlease try again.')

        continuation_var = input('Continue (Y/N)? ')
        if continuation_var.lower() == 'n':
            print('Quitting...')
            break

main()


"""
Goal: make a tool to let the user enter a number, then pick to and from currencies, and get the resulting exchange rate with converted number
"""
