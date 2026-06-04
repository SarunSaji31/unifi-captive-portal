import requests
import urllib3
from flask import current_app

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

#session fun
def get_unifi_session(url, username, password):
    session = requests.Session()

    login_url = f"{url}/api/login"

    payload = {
        "username": username,
        "password": password
    }

    response = session.post(login_url, json=payload, verify=False)

    if response.status_code != 200:
        raise Exception(f"UniFi login failed: {response.status_code}")

    return session

#guest auth Function

def authorize_guest(mac_address, minutes=60):
    if current_app.config["MOCK_UNIFI"]:
        current_app.logger.info(f"[MOCK] Authorized {mac_address} for {minutes} minutes")
        return True

#config retrieval
    url      = current_app.config["UNIFI_URL"]
    username = current_app.config["UNIFI_USERNAME"]
    password = current_app.config["UNIFI_PASSWORD"]
    site     = current_app.config["UNIFI_SITE"]
    
    try:
        session = get_unifi_session(url, username, password)  #authorization api call

        authorize_url = f"{url}/api/s/{site}/cmd/stamgr"

        payload = {
            "cmd"    : "authorize-guest",
            "mac"    : mac_address,
            "minutes": minutes
        }

        response = session.post(authorize_url, json=payload, verify=False)

        if response.status_code != 200:
            raise Exception(f"Authorization failed: {response.status_code}")

        return True

#Error Handling
    except Exception as e:
        current_app.logger.error(f"UniFi error: {str(e)}")
        return False