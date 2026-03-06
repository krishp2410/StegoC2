import sys
import os
from uuid import uuid4

import requests
from stegano import lsb

def get_results(url: str) -> None:
    print(f"Fetching response from: {url}")
    try:
        headers: dict[str, str] = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'}
        response: requests.Response = requests.get(url, headers=headers, allow_redirects=True)
        temp_filename: str = f"{uuid4().hex}.png"
        
        with open(temp_filename, 'wb') as f:
            f.write(response.content)

        secret_data: str = lsb.reveal(temp_filename)
        
        if os.path.exists(temp_filename):
            os.remove(temp_filename)

        if secret_data:
            print("\n" + "="*50)
            print("Incomming Data:")
            print(secret_data)
            print("="*50)
        else:
            print("No data found. The image might be corrupted or empty.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 receiver.py <RESPONSE_URL>")
        sys.exit(1)
    
    print("="*50)
    print("SOCIAL STEGO C2 (Reciever)")
    print("="*50)
    get_results(sys.argv[1])
