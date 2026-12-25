import requests

import os
from dotenv import load_dotenv

import sys

from tabulate import tabulate

# Definition:
# A URL is reachable if we receive a valid HTTP response within our configured timeout, regardless of its status code.

def produce_report():

    results = []

    load_dotenv()

    url_string = os.getenv('REPORT_URLS')

    if not url_string:
        sys.exit('REPORT_URLS invalid, exiting.')

    urls = url_string.split(',')

    for url in urls:
        result = {}

        result['URL'] = url

        try:
            response = requests.get(url, timeout=10)

            result['Reachable'] = True

            result['Status'] = response.status_code

            result['Response time (ms)'] = round(response.elapsed.total_seconds() * 1000)

            result['Error'] = 'N/A'

        except requests.RequestException as requests_exception:

            result['Reachable'] = False
            result['Status'] = 'N/A'
            result['Response time (ms)'] = 'N/A'
            result['Error'] = type(requests_exception).__name__

        results.append(result)

    return results


results = produce_report()

print(tabulate(results, headers='keys'))
