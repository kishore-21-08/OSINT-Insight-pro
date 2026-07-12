import requests


HEADERS = {
    "User-Agent": "Mozilla/5.0"
}


def check(url):

    try:

        r = requests.get(
            url,
            headers=HEADERS,
            timeout=5,
            allow_redirects=True
        )

        return r.status_code == 200

    except:

        return False


def lookup_username(username):

    sites = {

        "GitHub":
        f"https://github.com/{username}",

        "GitLab":
        f"https://gitlab.com/{username}",

        "CodePen":
        f"https://codepen.io/{username}",

        "Dev.to":
        f"https://dev.to/{username}",

        "Replit":
        f"https://replit.com/@{username}",

        "HackerOne":
        f"https://hackerone.com/{username}",

        "Medium":
        f"https://medium.com/@{username}",

        "Pinterest":
        f"https://www.pinterest.com/{username}/",

        "Reddit":
        f"https://www.reddit.com/user/{username}/",

        "Steam":
        f"https://steamcommunity.com/id/{username}/",

        "Kaggle":
        f"https://www.kaggle.com/{username}",

        "DockerHub":
        f"https://hub.docker.com/u/{username}",

        "Bitbucket":
        f"https://bitbucket.org/{username}",

        "Gravatar":
        f"https://gravatar.com/{username}"

    }

    result = {

        "Target": username,

        "Status": "Completed",

        "Profiles Found": 0

    }

    count = 0

    for site, url in sites.items():

        if check(url):

            result[site] = url

            count += 1

    result["Profiles Found"] = count

    return result