import os

from osintlab import email_username, image_meta, phone, report

SAMPLES = os.path.join(os.path.dirname(__file__), "..", "data", "samples")


def test_email_format():
    assert email_username.is_valid_email_format("test@example.com")
    assert not email_username.is_valid_email_format("pas-un-email")


def test_phone_belgium():
    resultat = phone.analyze_phone("+32470123456")
    assert resultat["valide"] is True
    assert resultat["pays"] == "Belgique"


def test_image_gps_present():
    exif = image_meta.extract_exif(os.path.join(SAMPLES, "exemple_avec_gps.jpg"))
    coords = image_meta.gps_to_decimal(exif)
    assert coords is not None
    lat, lon = coords
    assert 50.8 < lat < 50.9
    assert 4.3 < lon < 4.4


def test_image_gps_absent():
    exif = image_meta.extract_exif(os.path.join(SAMPLES, "exemple_sans_gps.jpg"))
    assert image_meta.gps_to_decimal(exif) is None


def test_report_sections_order():
    texte = report.build_report("Titre", {"SOURCES": ["a"], "INFORMATION": "b"})
    assert texte.index("## INFORMATION") < texte.index("## SOURCES")
