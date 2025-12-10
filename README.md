# Grozoom-Ventures-Technology-assignment
📌 Secure Portal Login Automation — Internship Task

This repository contains a Python solution for automating login to a protected internal portal:

🔗 Target Portal: http://51.195.24.179:5005
🔑 Credentials: intern / 1234
🛡️ The portal uses JavaScript-based signing & encryption, which must be reverse-engineered and replicated in Python.

🎯 Objective

Write a Python script (solve.py) that:

Generates the correct cryptographic signature used by the website.

Sends a valid login request using Python requests only.

Prints the success message + hidden flag returned by the server.

🔍 Reverse Engineering Steps

Open the site in a browser.

Inspect login request via DevTools → Network Tab.

Locate the JS file generating the signature/hash.

Replicate the exact logic in Python:

Same algorithm (e.g. HMAC-SHA256, SHA1, etc.)

Same format (hex, base64, uppercase/lowercase)

Same input order (e.g. username + password + timestamp).

🚫 Rules & Restrictions
Allowed	Not Allowed
requests, httpx, direct HTTP	Selenium, Puppeteer, Playwright, any browser automation
Reverse engineering JS	Copying tokens manually
Python-generated signature	Using browser values
📁 Repository Structure
├── solve.py     # Final login script
└── README.md    # Project documentation

▶️ Run the script
python3 solve.py


If implemented correctly, the script prints:

[+] Login Successful!
[+] Flag: <SECRET_FLAG_HERE>

🛠️ Tech Used

Python (requests, hashlib, hmac, base64)

Browser DevTools

JavaScript reverse engineering

📜 Disclaimer

This repository is solely for educational and internship evaluation purposes.
⚠️ Do not use these techniques for unauthorized access.
