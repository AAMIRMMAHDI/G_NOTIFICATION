# core/mailersend.py
import requests

API_TOKEN = "mlsn.9002bb9f31c187a535bdc8d11e955d1bfe609d10e9bf188e22cec1aa25047ef7"
SENDER_EMAIL = "MS_DPPvcc@test-51ndgwvn27qlzqx8.mlsender.net"

def send_email(to_email, subject, html_content):
    url = "https://api.mailersend.com/v1/email"
    headers = {
        "Authorization": f"Bearer {API_TOKEN}",
        "Content-Type": "application/json"
    }
    data = {
        "from": {"email": SENDER_EMAIL},
        "to": [{"email": to_email}],
        "subject": subject,
        "html": html_content
    }
    response = requests.post(url, headers=headers, json=data)
    try:
        result = response.json()
    except ValueError:
        result = {"message": "No JSON returned", "status_code": response.status_code}
    
    return response.status_code, result
