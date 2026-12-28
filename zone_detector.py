def detect_yellow_zone(price, zone_low, zone_high):
    if zone_low <= price <= zone_high:
        return {
            "touched": True,
            "price": price,
            "zone_low": zone_low,
            "zone_high": zone_high
        }

    return {
        "touched": False,
        "price": price,
        "zone_low": zone_low,
        "zone_high": zone_high
    }
