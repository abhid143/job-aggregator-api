import requests
from app.core.config import ADZUNA_APP_ID, ADZUNA_APP_KEY


def fetch_jobs(keyword, location=None, page=1):

    url = f"https://api.adzuna.com/v1/api/jobs/in/search/{page}"

    params = {
        "app_id": ADZUNA_APP_ID,
        "app_key": ADZUNA_APP_KEY,
        "what": keyword
    }

    if location:
        params["where"] = location

    response = requests.get(url, params=params)

    data = response.json()

    jobs = []

    for job in data.get("results", []):
        jobs.append({
            "title": job["title"],
            "company": job["company"]["display_name"],
            "location": job["location"]["display_name"],
            "url": job["redirect_url"]
        })

    return jobs