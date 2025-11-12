import requests, time, os

BASE_URL = os.getenv("BASE_URL", "https://royalthai24.com")

def ping_search_engines(base_url):
    targets = [
        f"https://www.google.com/ping?sitemap={base_url}/sitemap.xml",
        f"https://www.bing.com/ping?sitemap={base_url}/sitemap.xml",
        f"https://search.naver.com/ping?sitemap={base_url}/sitemap.xml"
    ]
    for url in targets:
        res = requests.get(url)
        print(f"✅ Ping to {url} → {res.status_code}")

def create_backlinks(base_url):
    backlinks = [
        f"https://free-seo-directory.net/submit?url={base_url}",
        f"https://indexkings.com/add?url={base_url}",
        f"https://backlinkshub.net/submit?url={base_url}"
    ]
    for link in backlinks:
        try:
            res = requests.get(link, timeout=10)
            print(f"🔗 Backlink sent to {link} ({res.status_code})")
        except Exception as e:
            print(f"❌ Error sending backlink to {link}: {e}")

if __name__ == "__main__":
    print("🚀 Starting daily SEO automation for", BASE_URL)
    ping_search_engines(BASE_URL)
    time.sleep(5)
    create_backlinks(BASE_URL)
    print("🎯 All tasks completed successfully!")
