from selenium import webdriver
from selenium.webdriver.common.by import By
from time import sleep
from rich.console import Console
from scanners.platforms import EMAIL_PLATFORMS

console = Console()

def email_scan(email):
    driver = webdriver.Chrome()
    found = 0

    for platform, data in EMAIL_PLATFORMS.items():
        console.print(f"[*] Checking {platform}...", style="yellow")

        driver.get(data["url"])
        sleep(2)

        try:
            email_input = driver.find_element(By.NAME, data["input_name"])
            email_input.send_keys(email)
            email_input.submit()
            sleep(3)

            page = driver.page_source.lower()

            if "email" in page or "reset" in page:
                console.print(f"[✔] {platform} email registered", style="green")
                found += 1
            else:
                console.print(f"[✘] {platform} email not found", style="red")

        except Exception as e:
            console.print(f"[!] {platform} error: {e}", style="red")

        console.print()

    driver.quit()
    return len(EMAIL_PLATFORMS), found
