import requests
import json

def send_hoichoi_otp():
    # The API endpoint
    url = "https://prod-api.hoichoi.dev/core/api/v1/auth/signinup/code"
    
    # Input phone number
    phone = input("Enter phone number (e.g., +88018XXXXXXXX): ")
    
    # Data to send
    payload = {
        "phoneNumber": phone,
        "platform": "MOBILE_WEB"
    }
    
    # Headers to make the request look official
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Origin": "https://www.hoichoi.tv",
        "Referer": "https://www.hoichoi.tv/",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }

    print(f"\nSending request for {phone}...")

    try:
        # Sending the POST request
        response = requests.post(url, data=json.dumps(payload), headers=headers)
        
        # Check if successful
        if response.status_code == 200:
            print("✅ Success! OTP should be arriving shortly.")
            print("Server Response:", response.json())
        else:
            print(f"❌ Failed. Status Code: {response.status_code}")
            print("Response:", response.text)
            
    except Exception as e:
        print(f"⚠️ An error occurred: {e}")

if __name__ == "__main__":
    send_hoichoi_otp()