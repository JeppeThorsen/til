import requests

import os
from dotenv import load_dotenv

from requests.exceptions import HTTPError

def extract_sites() -> list:
    load_dotenv()
    sites_string = str(os.getenv('SITES'))
    print(f'sites_string is {sites_string}')
    sites_list = sites_string.split(',')
    print(f'sites_list is {sites_list}')
    return sites_list

print('calling extract_sites now...')
SITES = extract_sites()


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
            print(f'{site} uses {response.encoding} encoding.')

reach_sites(SITES)
