import requests
import json

# Configuration
API_KEY = "YOUR_HASDATA_API_KEY"
TARGET_URL = "https://www.amazon.com/dp/B0DMXKG2QL/" 

# We want to audit pricing across these specific markets
TARGET_REGIONS = ["US", "DE", "IN", "BR"]

def get_price_from_region(country_code):
    """
    Fetches the price as seen by a user in a specific country.
    """
    payload = {
        "url": TARGET_URL,
        "proxyType": "residential",
        # This parameter routes traffic through a physical ISP in the target nation
        "proxyCountry": country_code, 
        "jsRendering": True,
        # Using AI extraction to handle different layouts/languages per region automatically
        "aiExtractRules": {
            "price": {
                "type": "string",
                "description": "The price of current product variant"
            }
        }
    }

    try:
        response = requests.post(
            "https://api.hasdata.com/scrape/web",
            headers={"x-api-key": API_KEY, "Content-Type": "application/json"},
            json=payload,
            timeout=45
        )
        
        if response.status_code == 200:
            data = response.json()
            raw_price = data.get("aiResponse", {}).get("price")
            return raw_price
        else:
            return f"Error {response.status_code}"
            
    except Exception as e:
        return f"Failed: {str(e)}"

# Execution Loop
print(f"{'Region':6} | {'Detected Price':20}")
print("-" * 30)

for region in TARGET_REGIONS:
    price_display = get_price_from_region(region)
    shown = str(price_display) if price_display else "no price (challenge or layout variant)"
    print(f"{region:6} | {shown:40}")


# Example Output Logic:
# Region | Detected Price      
# ------------------------------
# US     | $24.69
# DE     | EUR 17.56
# IN     | INR 1,848.03 
# BR     | $24.69