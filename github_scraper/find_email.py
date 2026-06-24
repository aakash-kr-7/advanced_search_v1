import json
import requests
import re
import time

EMAIL_REGEX = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

HEADERS = {"User-Agent": "Mozilla/5.0"}

with open("users.json", "r", encoding="utf-8") as f:
    users = json.load(f)

print("Total users:", len(users))


for i, user in enumerate(users):

    email = None

    try:
        # 1. profile page
        html = requests.get(
            user["profile_url"],
            headers=HEADERS,
            timeout=10   # 🔥 IMPORTANT
        ).text

        emails = re.findall(EMAIL_REGEX, html)
        if emails:
            email = emails[0]

        # 2. README fallback
        if not email and user.get("username"):

            username = user["username"]

            readme_url = f"https://raw.githubusercontent.com/{username}/{username}/main/README.md"

            try:
                readme = requests.get(
                    readme_url,
                    headers=HEADERS,
                    timeout=10
                ).text

                emails = re.findall(EMAIL_REGEX, readme)
                if emails:
                    email = emails[0]

            except:
                pass

    except Exception as e:
        print(f"[SKIP] {user.get('username')} -> {e}")

    user["email"] = email

    print(i, user.get("username"), "->", email)

    # 🔥 prevents GitHub blocking you
    time.sleep(0.4)


with open("users_with_emails.json", "w", encoding="utf-8") as f:
    json.dump(users, f, indent=2, ensure_ascii=False)

print("Saved users_with_emails.json")