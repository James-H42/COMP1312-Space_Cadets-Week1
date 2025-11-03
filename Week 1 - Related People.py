# 09-10-2025 - Related People to User

import requests
from bs4 import BeautifulSoup
from requests.auth import HTTPBasicAuth
userAuth = HTTPBasicAuth("jmh1g25", "45h1tak3.W00f42")












INITIAL_URL = "https://secure.ecs.soton.ac.uk/people/dem/related_people"
HTMLResponse = requests.get(INITIAL_URL, auth=userAuth)
soup = BeautifulSoup(HTMLResponse.content, "html.parser")
print(soup.prettify())

"""
Microsoft Web Authentication uses OpenAuth 2.0
Required data fields (stored as cookies):
session = assigned elsewhere
RemoteToken = data before email address
token = assigned elsewhere
userID = assigned elsewhere
userName = data before email address
"""