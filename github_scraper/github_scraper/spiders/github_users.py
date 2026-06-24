import scrapy
from pathlib import Path


TEMP_DIR = Path(__file__).resolve().parents[3] / "temp"


class GithubUsersSpider(scrapy.Spider):
    name = "github_users"

    custom_settings = {
        "USER_AGENT": "Mozilla/5.0",
        "DOWNLOAD_DELAY": 1,
        "ROBOTSTXT_OBEY": False,
    }

    start_urls = [
    # Data / AI
    "https://github.com/search?q=data+scientist+india&type=users&p=1",
    "https://github.com/search?q=machine+learning+india&type=users&p=1",
    "https://github.com/search?q=ai+engineer+india&type=users&p=1",

    # Software dev
    "https://github.com/search?q=python+developer+india&type=users&p=1",
    "https://github.com/search?q=backend+developer+india&type=users&p=1",
    "https://github.com/search?q=full+stack+developer+india&type=users&p=1",

    # DevOps / Cloud
    "https://github.com/search?q=devops+engineer+india&type=users&p=1",
    "https://github.com/search?q=cloud+engineer+india&type=users&p=1",

    # General tech
    "https://github.com/search?q=software+engineer+india&type=users&p=1",
    ]

    def start_requests(self):
        TEMP_DIR.mkdir(exist_ok=True)
        print("[github_scraper] start")
        yield from super().start_requests()

    def parse(self, response):

        # Only real profile links (/username)
        profile_links = response.css('a[href^="/"]::attr(href)').getall()

        profile_links = [
            link for link in profile_links
            if link.count("/") == 1
            and link not in ["/search", "/features", "/topics", "/trending"]
        ]

        for link in profile_links:
            yield response.follow(link, self.parse_profile)
        next_page = response.css('a[rel="next"]::attr(href)').get()

        if next_page:
            yield response.follow(next_page, self.parse)

    def parse_profile(self, response):

        def clean(x):
            return x.strip() if x else ""

        name = response.css('span.p-name::text, [itemprop="name"]::text').get()
        username = response.css('span.p-nickname::text, [itemprop="additionalName"]::text').get()

        bio = response.css('div.p-note::text, .p-note::text').get()
        company = response.css('[itemprop="worksFor"] .p-org::text, .p-org::text').get()
        location = response.css('[itemprop="homeLocation"] .p-label::text, .p-label::text').get()

        yield {
            "name": response.css(
                '[itemprop="name"]::text'
            ).get(default='').strip(),
            "username": clean(username),
            "bio": response.xpath(
                '//*[contains(@class,"p-note")]//text()'
            ).get(default='').strip(),

            "company": response.xpath(
                '//*[@itemprop="worksFor"]//*[contains(@class,"p-org")]//text()'
            ).get(default='').strip(),
            "location": clean(location),
            "profile_url": response.url
        }

    def closed(self, reason):
        print(f"[github_scraper] end ({reason})")
