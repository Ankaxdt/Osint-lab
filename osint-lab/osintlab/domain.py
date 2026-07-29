"""Reconnaissance de domaines : WHOIS, DNS, certificats, IP."""
from __future__ import annotations

import socket

import dns.resolver
import requests
import whois


def whois_lookup(domain: str) -> dict:
    """Interroge le WHOIS public d'un domaine."""
    try:
        w = whois.whois(domain)
        return {
            "domain_name": w.domain_name,
            "registrar": w.registrar,
            "creation_date": str(w.creation_date),
            "expiration_date": str(w.expiration_date),
            "name_servers": w.name_servers,
            "emails": w.emails,
            "org": getattr(w, "org", None),
            "country": getattr(w, "country", None),
        }
    except Exception as e:
        return {"error": str(e)}


def dns_records(domain: str) -> dict:
    """Récupère les enregistrements DNS courants (A, AAAA, MX, NS, TXT, SOA)."""
    records: dict[str, list[str]] = {}
    for rtype in ["A", "AAAA", "MX", "NS", "TXT", "SOA"]:
        try:
            answers = dns.resolver.resolve(domain, rtype)
            records[rtype] = [str(r) for r in answers]
        except Exception:
            records[rtype] = []
    return records


def resolve_ip(domain: str) -> str | None:
    """Résout l'adresse IP principale d'un domaine."""
    try:
        return socket.gethostbyname(domain)
    except socket.gaierror:
        return None


def subdomains_crtsh(domain: str) -> list[str]:
    """Liste les sous-domaines connus via les journaux de certificats (crt.sh)."""
    url = f"https://crt.sh/?q=%25.{domain}&output=json"
    try:
        resp = requests.get(url, timeout=15)
        resp.raise_for_status()
        data = resp.json()
        names = set()
        for entry in data:
            for n in entry.get("name_value", "").split("\n"):
                names.add(n.strip().lstrip("*."))
        return sorted(names)
    except Exception:
        return []


def ip_geolocation(ip: str) -> dict:
    """Géolocalisation approximative d'une IP (service public ip-api.com)."""
    try:
        resp = requests.get(f"http://ip-api.com/json/{ip}", timeout=10)
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        return {"error": str(e)}
