import requests
import time
import random
import os

def generate_username():
    names = ["budi", "santi", "dika", "ari", "maya", "dimas", "nina", "eko", "citra", "fajar"]
    adjectives = ["hebat", "ceria", "santai", "pintar", "keren", "berani", "senang", "maju"]
    name = random.choice(names)
    adj = random.choice(adjectives)
    num = random.randint(10, 99)

    return f"{name}{adj}{num}"

def get_inbox(username, domain):
    url = f"https://www.1secmail.com/api/v1/?action=getMessages&login={username}&domain={domain}"
    try:
        response = requests.get(url, timeout=10)
        if response.status_code == 200 and response.text.strip():
            return response.json()
        return []
    except:
        return []

def read_message(username, domain, msg_id):
    url = f"https://www.1secmail.com/api/v1/?action=readMessage&login={username}&domain={domain}&id={msg_id}"
    try:
        response = requests.get(url, timeout=10)
        return response.json()
    except:
        return None


domain = "1secmail.com"
username = generate_username()
email_address = f"{username}@{domain}"

os.system("clear")
print(" --- TEMPMAIL ---")
print(f" Email: {email_address}")
print("\n Menunggu pesan...  (Ctrl+C untuk keluar)")

seen_ids = set()

try:
    while True:
        emails = get_inbox(username, domain)
        if emails:
            for e in emails:
                if e['id'] not in seen_ids:
                    msg = read_message(username, domain, e['id'])
                    if msg:
                        print(f"\n{'='*35}")
                        print(f"PENGIRIM: {msg['from']}")
                        print(f"SUBJEK  : {msg['subject']}")
                        print(f"ISI     : \n{msg['textBody']}")
                        print(f"{'='*35}")
                        seen_ids.add(e['id'])
        time.sleep(10)
except KeyboardInterrupt:
    print("\nProgram dihentikan.")
