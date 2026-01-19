import requests
import random

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/121.0.0.0 Safari/537.36"
]

def build_headers():
    """
    Human-like, English, UK-oriented headers
    """
    return {
        "User-Agent": random.choice(USER_AGENTS),

        # Force English (UK preferred)
        "Accept-Language": "en-GB,en;q=0.9,en-US;q=0.8",

        "Accept": (
            "text/html,application/xhtml+xml,"
            "application/xml;q=0.9,image/webp,*/*;q=0.8"
        ),

        "Referer": "https://www.google.co.uk/",
        "DNT": "1",

        # Modern browser behavior
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1",

        # UK hint (NOT real IP spoofing)
        "X-Forwarded-For": "81.2.69.142"  # London-based BT IP block example
    }

def fetch(url, timeout=10):
    """
    Generic HTTP GET request with human-like headers
    Returns: (status_code, response_text)
    """
    try:
        response = requests.get(
            url,
            headers=build_headers(),
            timeout=timeout,
            allow_redirects=True
        )

        return response.status_code, response.text

    except requests.RequestException as e:
        return None, str(e)
