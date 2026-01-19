Promise OSINT

Promise OSINT is a modular, terminal-based Open Source Intelligence (OSINT) scanner designed to identify the online presence of usernames and email addresses across multiple platforms using ethical and legal reconnaissance techniques.

Inspired by the analytical precision and adaptive power of Nei Ōkawamura from Chained Soldier, Promise OSINT emphasizes accuracy, controlled automation, and human-like network behavior.

✦ Key Features

Username Enumeration

Detects the existence of usernames across predefined platforms

Uses platform-specific verification logic:

HTTP status code analysis

HTML content validation

Profile structure fingerprinting

Email Enumeration

Selenium-based automated checks

Interacts with official “Forgot Password” or account recovery pages

Analyzes platform feedback messages to infer account existence

Human-like Network Behavior

Realistic browser headers

English language enforcement

London-based locale and timezone simulation

Anti-bot–aware request patterns

Normalized Results Engine

All findings are aggregated into a unified data structure

Each result includes:

Platform name

Status (FOUND / NOT FOUND / UNKNOWN)

Verification method (HTTP / HTML / MESSAGE)

Evidence reference (URL or response indicator)

Clean Terminal UI

ASCII banner on startup

Dark-themed, readable output

Real-time scan feedback

Clear summary at completion

✦ Project Structure
Promise/
│
├── main.py                 # Entry point
├── banner.py               # ASCII banner and UI theme
├── requirements.txt
│
├── core/
│   ├── scanner.py          # Scan orchestration
│   ├── normalize.py        # Result normalization logic
│   ├── http_client.py      # Requests + headers + user-agent
│
├── scanners/
│   ├── username_scanner.py # Username scan logic
│   ├── email_scanner.py    # Selenium-based email scanning
│
├── data/
│   └── platforms.py        # Platform definitions & rules
│
└── utils/
    ├── logger.py
    └── helpers.py

✦ How It Works
Username Scan

Loads platform definitions from platforms.py

Generates profile URLs dynamically

Sends HTTP requests with realistic headers

Verifies existence using:

Status codes (e.g., GitHub: 200 vs 404)

HTML content markers (e.g., Reddit, Instagram)

Email Scan

Launches Selenium-controlled browser instances

Navigates to official recovery pages

Submits the target email

Parses returned messages such as:

“No account found”

“Password reset email sent”

✦ Ethical Use Notice

Promise OSINT is intended strictly for legal and ethical purposes.

This tool is designed for:

Defensive security research

Account exposure awareness

OSINT education

Red team simulations with authorization

Misuse of this tool is the sole responsibility of the user.

✦ Inspiration Note

The name Promise reflects certainty through analysis —
much like Nei Ōkawamura, whose ability represents absolute control achieved through precision and discipline rather than chaos.

✦ Disclaimer

This project is not affiliated with any platform referenced during scans.
All trademarks and service names belong to their respective owners.
