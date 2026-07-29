"""Extraction de métadonnées EXIF et géolocalisation d'images."""
from __future__ import annotations

from PIL import Image
from PIL.ExifTags import GPSTAGS, TAGS


def _convert_to_degrees(value) -> float:
    d, m, s = value
    return float(d) + (float(m) / 60.0) + (float(s) / 3600.0)


def extract_exif(path: str) -> dict:
    """Extrait les métadonnées EXIF d'une image (dont le bloc GPS s'il existe)."""
    img = Image.open(path)
    exif_data = img.getexif()
    if not exif_data:
        return {}

    result = {}
    gps_info = {}
    for tag_id, value in exif_data.items():
        tag = TAGS.get(tag_id, tag_id)
        if tag == "GPSInfo":
            gps_raw = exif_data.get_ifd(tag_id)
            for gps_id, gps_val in gps_raw.items():
                gps_tag = GPSTAGS.get(gps_id, gps_id)
                gps_info[gps_tag] = gps_val
        else:
            result[str(tag)] = value
    if gps_info:
        result["GPSInfo"] = gps_info
    return result


def gps_to_decimal(exif: dict) -> tuple[float, float] | None:
    """Convertit le bloc GPSInfo EXIF en (latitude, longitude) décimales."""
    gps = exif.get("GPSInfo")
    if not gps:
        return None
    try:
        lat = _convert_to_degrees(gps["GPSLatitude"])
        if gps.get("GPSLatitudeRef") == "S":
            lat = -lat
        lon = _convert_to_degrees(gps["GPSLongitude"])
        if gps.get("GPSLongitudeRef") == "W":
            lon = -lon
        return (lat, lon)
    except KeyError:
        return None


def google_maps_link(lat: float, lon: float) -> str:
    return f"https://www.google.com/maps?q={lat},{lon}"
