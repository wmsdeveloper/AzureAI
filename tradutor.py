import requests
from docx import Document
import os

subscription_key = "private_subscription"
endpoint = "https://api.cognitivemicrosofttranslator.com"
location = "eastus2"
language_destination = "pt-br"

def translator_text(text, target_language):
  path = "/translate"
  constructed_url = endpoint + path
  headers = {
      'Ocp-Apim-Subscription-Key': subscription_key,
      'Ocp-Apim-Subscription-Region': location,
      'Content-type': 'application/json',
      'X-ClientTraceId': str(os.urandom(16))
  }

  body = [{
      'text': text
  }]

parms = {
    'api-version': '3.0',
    'from': 'en',
    'to': target_language
}

request = resquests.post(constructed_url, params=params, headers=headers, json=body)
response = request.json()
return response[0]["tanslators"][0]["text"]
