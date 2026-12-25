import requests

import os
from dotenv import load_dotenv

import sys

def extract_sites(VAR: str) -> list | None: # extract sites from .env

    load_dotenv()

    sites_string = os.getenv(VAR)

    if not sites_string:
        raise sys.exit('VAR must contain at least one valid URL') # if triggered, payload from .env is not valid, exit

    sites_list = sites_string.split(',')

    print(f'list of sites is {sites_list}')

    return sites_list


def check_sites(SITES: list) -> None: # GET on sites from .env
    for site in SITES:
        try:
            response = requests.get(site) # fetch site
            response.raise_for_status() # success on 100-399, exceptions above

        except requests.RequestException as requests_err:
            print(f'Requests error encountered as {requests_err}')

        else:
            print(f'Site {site} is up, fetch returned code {response.status_code}')

SITES = extract_sites('VALIDS')

check_sites(SITES)
