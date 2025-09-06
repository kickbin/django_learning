'''
before starting to troubleshoot, check for mandatory fields for each of the "application"'s GET / POST 
'''
import requests
from bs4 import BeautifulSoup
import re

def get_csrf_mid_token(response_text):
    # response text
    # name="csrfmiddlewaretoken" value="eIs9ifOHwpDYEp1wJ6gBp2VegmMWA0pEDTaYFoChQtCE2vjZNIUK9lzrszCFkWZD">
    # get csrf middleware token
    bool_words_digits = r'csrfmiddlewaretoken" value="([A-Za-z0-9]+)"'
    csrf_midtoken = re.search(bool_words_digits, response_text).group(1)
    print(f'csrfmiddlewaretoken: {csrf_midtoken}')
    return csrf_midtoken


def send_post(post_url, post_form_data):
    post_request = session.post(
        post_url, headers=headers, data=post_form_data)
    # display results
    soup = BeautifulSoup(post_request.text, 'html.parser')
    print(soup)


session = requests.Session()

site = 'http://127.0.0.1:8000/polls/1/'
origin = 'http://127.0.0.1:8000'
headers = {
    'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36',
    'Origin': origin,
    'Referer': site,
}
resp = session.get(site, headers=headers, verify=False)
csrf_midtoken = get_csrf_mid_token(resp.text)

POST_URL= 'http://127.0.0.1:8000/polls/1/vote/'
POST_FORM_DATA = {
    'csrfmiddlewaretoken': csrf_midtoken,
    'choice': 1,
}
send_post(POST_URL, POST_FORM_DATA)
