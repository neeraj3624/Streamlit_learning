import requests
from bs4 import BeautifulSoup

def get_score(team_name):
    query = "+".join(team_name.split()) + "+cricket+score"
    url = f"https://www.google.com/search?q={query}"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    r = requests.get(url, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    scores = soup.select_one(".imso_mh_scr-sep")
    if not scores:
        return {"error": "Score block not found"}

    score1 = scores.select_one(".imspo_mh_cricket_first-score")
    score2 = scores.select_one(".imspo_mh_cricket_second-score")

    team_names = [
        t.get_text(strip=True)
        for t in soup.select(".kno-fb-ctx span")
    ]

    summary = soup.select_one(".imso_mh_score-txt")

    return {
        "teams": team_names,
        "score_1": score1.get_text(strip=True) if score1 else None,
        "score_2": score2.get_text(strip=True) if score2 else None,
        "summary": summary.get_text(strip=True) if summary else None,
    }

print(get_score("Uganda"))
