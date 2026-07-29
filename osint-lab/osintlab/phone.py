"""Reconnaissance de numéros de téléphone (analyse hors-ligne)."""
from __future__ import annotations

import phonenumbers
from phonenumbers import carrier, geocoder, timezone


def analyze_phone(number: str, region: str | None = None) -> dict:
    """Analyse un numéro : validité, pays, opérateur, fuseau horaire.

    `region` (ex. "BE", "FR") aide à interpréter les numéros locaux
    saisis sans indicatif international.
    """
    try:
        parsed = phonenumbers.parse(number, region)
    except phonenumbers.NumberParseException as e:
        return {"error": str(e)}

    return {
        "e164": phonenumbers.format_number(parsed, phonenumbers.PhoneNumberFormat.E164),
        "valide": phonenumbers.is_valid_number(parsed),
        "possible": phonenumbers.is_possible_number(parsed),
        "pays": geocoder.description_for_number(parsed, "fr"),
        "operateur": carrier.name_for_number(parsed, "fr"),
        "fuseaux_horaires": timezone.time_zones_for_number(parsed),
        "type_numero": phonenumbers.number_type(parsed),
    }
