import json
import csv

# Load JSON file
with open("users_with_emails.json", "r", encoding="utf-8") as f:
    users = json.load(f)

# Decide CSV columns
fields = ["name", "username", "bio", "company", "location", "profile_url", "email"]

# Write CSV file
with open("users_with_emails.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields)

    writer.writeheader()

    for user in users:
        writer.writerow({
            "name": user.get("name", ""),
            "username": user.get("username", ""),
            "bio": user.get("bio", ""),
            "company": user.get("company", ""),
            "location": user.get("location", ""),
            "profile_url": user.get("profile_url", ""),
            "email": user.get("email", "")
        })

print("Saved users_with_emails.csv")