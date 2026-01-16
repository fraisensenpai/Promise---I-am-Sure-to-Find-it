PLATFORMS = [
    {
        "name": "GitHub",
        "url": "https://github.com/{username}",
        "error_keywords": ["Not Found"],
        "status": 200
    },
    {
        "name": "X (Twitter with old name)",
        "url": "https://x.com/{username}",
        "error_keywords": ["This account doesn’t exist"],
        "status": 200
    },
    {
        "name": "Instagram",
        "url": "https://www.instagram.com/{username}/",
        "error_keywords": ["Sorry, this page isn't available"],
        "status": 200
    },
    {
        "name": "Reddit",
        "url": "https://www.reddit.com/user/{username}",
        "error_keywords": ["page not found"],
        "status": 200
    },
    {
        "name": "TikTok",
        "url": "https://www.tiktok.com/@{username}",
        "error_keywords": ["Couldn't find this account"],
        "status": 200
    }
]
