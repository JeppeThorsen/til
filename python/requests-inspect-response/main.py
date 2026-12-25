import requests

from requests.exceptions import HTTPError

SITES = ['https://httpbin.org',
    'https://httpbin.org/status/200',
    'http://httpbin.org/status/218',
    'https://httpbin.org/status/400',
    'https://httpbin.org/status/418']

def reach_sites(SITES: list) -> None:
    for site in SITES:
        try:
            response = requests.get(site) # fetch site
            response.raise_for_status() # success on 100-399, exceptions above

        except HTTPError as http_err: # handle HTTP codes 400 and above
            print(f'HTTP error occurred: {http_err}')

        except Exception as err: # handle other errors
            print(f'Another error occurred: {err}')

        else:
            print('Success!')
            print(f'Text on fetched site is {response.text}')

reach_sites(SITES)
