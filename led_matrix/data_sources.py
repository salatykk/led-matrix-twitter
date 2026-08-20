"""Data fetching for LED matrix display."""

import requests


def get_stock_quote(symbol: str, api_key: str = "") -> dict:
    if api_key:
        url = f"https://www.alphavantage.co/query"
        params = {
            "function": "GLOBAL_QUOTE",
            "symbol": symbol,
            "apikey": api_key,
        }
        try:
            resp = requests.get(url, params=params, timeout=10)
            data = resp.json().get("Global Quote", {})
            return {
                "symbol": symbol,
                "price": float(data.get("05. price", 0)),
                "change": float(data.get("09. change", 0)),
                "change_percent": data.get("10. change percent", "0%"),
            }
        except Exception:
            pass

    return {
        "symbol": symbol,
        "price": 0.0,
        "change": 0.0,
        "change_percent": "0%",
    }


def get_github_stars(owner: str, repo: str) -> dict:
    url = f"https://api.github.com/repos/{owner}/{repo}"
    headers = {"Accept": "application/vnd.github.v3+json"}

    try:
        resp = requests.get(url, headers=headers, timeout=10)
        data = resp.json()
        return {
            "repo": f"{owner}/{repo}",
            "stars": data.get("stargazers_count", 0),
            "forks": data.get("forks_count", 0),
            "language": data.get("language", "Unknown"),
        }
    except Exception:
        return {
            "repo": f"{owner}/{repo}",
            "stars": 0,
            "forks": 0,
            "language": "Unknown",
        }


def get_crypto_price(coin: str = "bitcoin") -> dict:
    url = f"https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": coin,
        "vs_currencies": "usd",
        "include_24hr_change": "true",
    }

    try:
        resp = requests.get(url, params=params, timeout=10)
        data = resp.json().get(coin, {})
        return {
            "coin": coin,
            "price": data.get("usd", 0),
            "change_24h": data.get("usd_24h_change", 0),
        }
    except Exception:
        return {
            "coin": coin,
            "price": 0,
            "change_24h": 0,
        }
