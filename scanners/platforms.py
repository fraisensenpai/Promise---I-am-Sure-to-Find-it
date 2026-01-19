USERNAME_PLATFORMS = {
    "Reddit": {
        "url": "https://www.reddit.com/user/{target}/",
        "method": "html"
    },
    "GitHub": {
        "url": "https://github.com/{target}",
        "method": "status"
    },
    "Instagram": {
        "url": "https://www.instagram.com/{target}/",
        "method": "html"
    }
}

EMAIL_PLATFORMS = {
    "Instagram": {
        "url": "https://www.instagram.com/accounts/password/reset/",
        "input_name": "emailOrUsername"
    },
    "GitHub": {
        "url": "https://github.com/password_reset",
        "input_name": "email"
    }
}
