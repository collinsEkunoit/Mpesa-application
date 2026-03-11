import requests
import json
from requests.auth import HTTPBasicAuth
from datetime import datetime
import base64


class MpesaC2bCredential:
    consumer_key = 'rtczoy3NusCxhffKL8rhRuKDA9r8qjcxouE3RqIASoZNrH5W'
    consumer_secret = 'y1DTAnUd0tcsVqjhDrmLY60PPqy32W774vnyM6fwBALvGL5v7nGEql3YmkyaKdvy'
    api_URL = 'https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials'


class MpesaAccessToken:
    @staticmethod
    def get_access_token():
        r = requests.get(MpesaC2bCredential.api_URL,
                         auth=HTTPBasicAuth(MpesaC2bCredential.consumer_key, MpesaC2bCredential.consumer_secret))
        if r.status_code == 200:
            try:
                mpesa_access_token = json.loads(r.text)
                return mpesa_access_token.get("access_token")
            except json.JSONDecodeError:
                print("Failed to parse JSON response:", r.text)
                return None
        else:
            print(f"API request failed with status code {r.status_code}: {r.text}")
            return None


class LipanaMpesaPpassword:
    Business_short_code = "174379"
    OffSetValue = '0'
    passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'

    @classmethod
    def get_timestamp(cls):
        return datetime.now().strftime('%Y%m%d%H%M%S')
    
    @classmethod
    def get_password(cls):
        lipa_time = cls.get_timestamp()
        data_to_encode = cls.Business_short_code + cls.passkey + lipa_time
        online_password = base64.b64encode(data_to_encode.encode())
        return online_password.decode('utf-8'), lipa_time