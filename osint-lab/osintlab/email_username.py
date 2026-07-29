"""Reconnaissance d'adresses email et de pseudonymes."""
from __future__ import annotations

import hashlib
import re

import dns.resolver
import requests

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# Sites vérifiés pour la présence d'un pseudonyme. À adapter selon l'enquête.
USERNAME_SITES = {
    "GitHub": "https://github.com/{u}",
    "GitLab": "https://gitlab.com/{u}",
    "Instagram": "https://www.instagram.com/{u}/",
    "X (Twitter)": "https://x.com/{u}",
    "Reddit": "https://www.reddit.com/user/{u}/about.json",
}


def is_valid_email_format(email: str) -> bool:
    """Vérifie que la syntaxe de l'adresse est correcte."""
    return bool(EMAIL_RE.match(email))


def domain_has_mx(email: str) -> bool:
    """Vérifie que le domaine de l'adresse accepte du courrier (MX)."""
    try:
        domain = email.split("@", 1)[1]
        answers = dns.resolver.resolve(domain, "MX")
        return len(answers) > 0
    except Exception:
        return False


def gravatar_hash(email: str) -> str:
    return hashlib.md5(email.strip().lower().encode("utf-8")).hexdigest()


def gravatar_exists(email: str) -> bool:
    """Vérifie l'existence d'un profil Gravatar associé à l'email."""
    h = gravatar_hash(email)
    try:
        resp = requests.get(f"https://www.gravatar.com/avatar/{h}?d=404", timeout=10)
        return resp.status_code == 200
    except Exception:
        return False


def check_username(username: str, timeout: int = 10) -> dict:
    """Vérifie la présence d'un pseudonyme sur une liste de plateformes.

    Requêtes polies, une par plateforme, à espacer/limiter en cas d'usage
    répété. Résultat indicatif : un code 200 ne confirme pas toujours
    l'existence du compte (pages de redirection, etc.) et doit être
    recoupé manuellement avant toute conclusion.
    """
    results = {}
    headers = {"User-Agent": "Mozilla/5.0 (OSINT-Lab research tool)"}
    for site, pattern in USERNAME_SITES.items():
        url = pattern.format(u=username)
        try:
            resp = requests.get(url, headers=headers, timeout=timeout, allow_redirects=True)
            results[site] = {
                "url": url,
                "status_code": resp.status_code,
                "presence_probable": resp.status_code == 200,
            }
        except Exception as e:
            results[site] = {"url": url, "error": str(e)}
    return results
