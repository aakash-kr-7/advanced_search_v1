# GitHub Developer Discovery Pipeline

A Python-based data pipeline that scrapes GitHub user profiles, extracts developer information, and enriches it with email discovery.

## Features
- Scrapes GitHub user search results
- Extracts profile data (name, username, bio, company, location)
- Expands dataset using multiple tech queries
- Email extraction from profile pages and README files
- Exports data to JSON and CSV

## Tech Stack
- Python
- Scrapy
- Requests
- Regex

## Output
- users.json
- users_with_emails.json
- users_with_emails.csv

## Note
This project is for educational purposes and demonstrates web scraping + data enrichment pipelines.