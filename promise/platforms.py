PLATFORMS = [
    {
        "name": "Reddit",
        "url": "https://www.reddit.com/user/{username}/",
        "check": ["content"],
        "negative_keywords": [
            "this account may have been banned or the username is incorrect",
            "sorry, nobody on reddit goes by that name"
        ]
    },
    {
        "name": "GitHub",
        "url": "https://github.com/{username}",
        "check": ["content"],
        "negative_keywords": [
            "page not found · github",
            "not found"
        ]
    },
    {
        "name": "Instagram",
        "url": "https://www.instagram.com/{username}/",
        "check": ["content"],
        "negative_keywords": [
            "the link may be broken or the profile may have been removed",
            "profile isn't available",
            "sorry, this page isn't available"
        ]
    }
]
