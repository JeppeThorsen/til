import requests

import os
from dotenv import load_dotenv

import sys

load_dotenv()

INVALIDS = os.getenv('INVALIDS')

if not INVALIDS:
    sys.exit('There was an error trying to read INVALIDS') # if raised, what's in INVALIDS is not a valid URL

URLS = INVALIDS.split(',')

print(f'List of URLs is {URLS}')

for url in URLS:
    try:
        response = requests.get(url, timeout=10)
        print(response)

    except requests.RequestException as request_err:
        print(f'got an error, error is: {request_err}')
