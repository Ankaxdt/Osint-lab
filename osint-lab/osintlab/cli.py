"""Interface en ligne de commande de l'OSINT Lab.

Exemples :
    python -m osintlab.cli domain example.com
    python -m osintlab.cli email test@example.com
    python -m osintlab.cli username jdupont
    python -m osintlab.cli phone "+32470123456"
    python -m osintlab.cli image data/samples/exemple.jpg
"""
from __future__ import annotations

import argparse
import json

from . import domain, email_username, image_meta, phone


def _print(data: dict) -> None:
    print(json.dumps(data, indent=2, ensure_ascii=False, default=str))


def cmd_domain(args: argparse.Namespace) -> None:
    ip = domain.resolve_ip(args.domain)
    _print(
        {
            "whois": domain.whois_lookup(args.domain),
            "dns": domain.dns_records(args.domain),
            "ip": ip,
            "geolocalisation_ip": domain.ip_geolocation(ip) if ip else None,
            "sous_domaines_crtsh": domain.subdomains_crtsh(args.domain),
        }
    )


def cmd_email(args: argparse.Namespace) -> None:
    _print(
        {
            "format_valide": email_username.is_valid_email_format(args.email),
            "domaine_accepte_courrier": email_username.domain_has_mx(args.email),
            "profil_gravatar": email_username.gravatar_exists(args.email),
        }
    )


def cmd_username(args: argparse.Namespace) -> None:
    _print(email_username.check_username(args.username))


def cmd_phone(args: argparse.Namespace) -> None:
    _print(phone.analyze_phone(args.number, args.region))


def cmd_image(args: argparse.Namespace) -> None:
    exif = image_meta.extract_exif(args.path)
    coords = image_meta.gps_to_decimal(exif)
    out = {"exif_present": bool(exif)}
    if coords:
        out["coordonnees"] = coords
        out["lien_carte"] = image_meta.google_maps_link(*coords)
    _print(out)


def main() -> None:
    parser = argparse.ArgumentParser(prog="osintlab", description="Boîte à outils OSINT")
    sub = parser.add_subparsers(dest="commande", required=True)

    p = sub.add_parser("domain", help="Reconnaissance d'un domaine")
    p.add_argument("domain")
    p.set_defaults(func=cmd_domain)

    p = sub.add_parser("email", help="Reconnaissance d'une adresse email")
    p.add_argument("email")
    p.set_defaults(func=cmd_email)

    p = sub.add_parser("username", help="Recherche d'un pseudonyme")
    p.add_argument("username")
    p.set_defaults(func=cmd_username)

    p = sub.add_parser("phone", help="Analyse d'un numéro de téléphone")
    p.add_argument("number")
    p.add_argument("--region", default=None, help="Indicatif pays, ex. BE, FR")
    p.set_defaults(func=cmd_phone)

    p = sub.add_parser("image", help="Extraction EXIF/GPS d'une image")
    p.add_argument("path")
    p.set_defaults(func=cmd_image)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
