import requests

site = 'https://httpbin.org/status/400'
# site_nonsense = 'https://api.somethingthatdefinitelyshouldntwork.com'

r = requests.request('GET', site)

if r.status_code == 200:
    print(f'status code is {r.status_code}, it\'s a success!')

else:
    print(f'status code is not 200, but instead {r.status_code}')
