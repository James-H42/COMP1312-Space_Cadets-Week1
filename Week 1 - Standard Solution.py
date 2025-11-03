# 07-10-2025 - Email Challenge
# Tasks:
# 1. Take email ID as input from user
# 2. Concatenate the email ID into the URL: https://www.ecs.soton.ac.uk/people/jsw
# 3. Send HTTP GET request to the URL
# 4. Parse the returned data into a readable form
# 5. Iterate through, find the user's name and output

# Libraries
import requests
from bs4 import BeautifulSoup

# Variables and Constants
INITIAL_URL = "https://www.ecs.soton.ac.uk/people/"
emailID = ""
userData = {}

"""
Setting up individual functions:
. search for HTML
. find and search for tags
. construct user dictionary
. output user data
"""

# Functions
def fetching_HTML (userID):
    lookupURL = INITIAL_URL + userID
    HTMLResponse = requests.get(lookupURL)
    soup = BeautifulSoup(HTMLResponse.content, "html.parser")
    return soup

def tag_extraction (parsedHTML):
    userData = {}
    metaTags = parsedHTML.find_all("meta", attrs={"content":True})
        # Construct a list for all meta tags that contained a value in content attribute
    for tag in metaTags:
        # Iterate through returned list to construct dictionary on user
        key = tag.get("name") or tag.get("property")
        value = tag.get("content")
        userData[key] = value
    return userData

def output_user_data (userData, userID):
    name = ""
    school = ""
    phoneNumber = ""
    faxNumber = ""

    try:
        # Try-except section due to some staff not having data for all tags
        name = userData["og:title"]
        school = userData["school_metatag"]
        phoneNumber = userData["og:phone_number"]
        faxNumber = userData["og:fax_number"]

        nameStopIndex = name.index("|")
        actualName = name[0:nameStopIndex-1]
            # Find position of the end of the user's name and strip additional data
    except:
        print("Not all information was available for this user.\n")

    print(f"""
    Details for {userID}:
    Name = {actualName}
    School = {school}
    Phone Number = {phoneNumber}
    Fax Number = {faxNumber}
    """)

# Main
emailID = input("Enter email ID of user to lookup: ")
html = fetching_HTML(emailID)
userData = tag_extraction(html)
output_user_data(userData, emailID)