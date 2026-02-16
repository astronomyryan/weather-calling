"""Geometry helpers."""

from shapely.geometry import Point, shape


def parse_geometry_safe(feature: dict):
    """Return GeoJSON geometry or None if missing."""
    if not isinstance(feature, dict):
        return None
    return feature.get("geometry")


def point_in_alert(lat: float, lon: float, alert_geometry) -> bool:
    """Return True if (lat, lon) lies within the alert polygon."""
    if not alert_geometry:
        return False

    try:
        polygon = shape(alert_geometry)
        point = Point(lon, lat)
        return point.within(polygon)
    except Exception:
        return False
