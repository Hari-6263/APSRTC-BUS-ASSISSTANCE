"""
Official APSRTC reference data: bus service categories, helplines,
enquiry desks, official portals, and public GTFS / open-data resources.
"""

from __future__ import annotations

from typing import Any

BUS_SERVICES: list[dict[str, Any]] = [
    {
        "id": "palle-velugu",
        "name": "Palle Velugu",
        "name_te": "పల్లె వెలుగు",
        "ac": False,
        "tier": "Rural / Ordinary",
        "best_for": "Rural & village connectivity to towns and district hubs; stops at all villages.",
        "best_for_te": "గ్రామీణ ప్రాంతాలను పట్టణాలు మరియు జిల్లా కేంద్రాలతో అనుసంధానించే బస్సు.",
    },
    {
        "id": "express",
        "name": "Express / Saptagiri Express",
        "name_te": "ఎక్స్‌ప్రెస్ / సప్తగిరి ఎక్స్‌ప్రెస్",
        "ac": False,
        "tier": "Limited Stop",
        "best_for": "Affordable point-to-point and limited-stop travel between major towns and cities.",
        "best_for_te": "ప్రధాన పట్టణాలు మరియు నగరాల మధ్య తక్కువ స్టాపులతో తక్కువ ధరలో ప్రయాణం.",
    },
    {
        "id": "ultra-deluxe",
        "name": "Ultra Deluxe",
        "name_te": "అల్ట్రా డీలక్స్",
        "ac": False,
        "tier": "Semi-Luxury",
        "best_for": "Push-back seating with extra legroom and smoother ride for medium-to-long distances.",
        "best_for_te": "పుష్-బ్యాక్ సీట్లు, ఎక్కువ లెగ్‌రూమ్‌తో మధ్యస్థ నుండి దూర ప్రయాణాలకు అనుకూలం.",
    },
    {
        "id": "super-luxury",
        "name": "Super Luxury",
        "name_te": "సూపర్ లగ్జరీ",
        "ac": False,
        "tier": "Luxury Non-AC",
        "best_for": "Popular push-back buses with improved suspension and luggage space for intercity/overnight travel.",
        "best_for_te": "ఇంటర్‌సిటీ మరియు రాత్రి ప్రయాణాలకు అనువైన పుష్-బ్యాక్ బస్సు.",
    },
    {
        "id": "indra",
        "name": "Indra (AC)",
        "name_te": "ఇంద్ర (AC)",
        "ac": True,
        "tier": "Entry AC",
        "best_for": "Entry-level air-conditioned semi-sleeper / push-back comfort on intercity routes.",
        "best_for_te": "ఇంటర్‌సిటీ రూట్లలో సరసమైన AC పుష్-బ్యాక్ ప్రయాణం.",
    },
    {
        "id": "garuda",
        "name": "Garuda / Garuda Plus (AC)",
        "name_te": "గరుడ / గరుడ ప్లస్ (AC)",
        "ac": True,
        "tier": "Premier AC",
        "best_for": "High-end Volvo/Scania/Benz/Leyland semi-sleepers connecting major hubs like Vijayawada, Hyderabad, Bengaluru & Chennai.",
        "best_for_te": "విజయవాడ, హైదరాబాద్, బెంగళూరు, చెన్నై వంటి ప్రధాన నగరాల మధ్య ప్రీమియం AC బస్సు.",
    },
    {
        "id": "amaravati",
        "name": "Amaravati (AC)",
        "name_te": "అమరావతి (AC)",
        "ac": True,
        "tier": "Elite Multi-Axle AC",
        "best_for": "Premium multi-axle Volvo/Scania coaches for elite intercity and interstate night routes.",
        "best_for_te": "రాత్రివేళ దూర ప్రయాణాలకు అత్యుత్తమ మల్టీ-యాక్సిల్ AC బస్సు.",
    },
    {
        "id": "vennela",
        "name": "Vennela (AC Sleeper)",
        "name_te": "వెన్నెల (AC స్లీపర్)",
        "ac": True,
        "tier": "AC Sleeper",
        "best_for": "Full-fledged AC sleeper berths designed for comfortable overnight long-haul journeys.",
        "best_for_te": "దూరపు రాత్రి ప్రయాణాలకు పూర్తిస్థాయి AC స్లీపర్ బస్సు.",
    },
    {
        "id": "city",
        "name": "City Services (Metro Express / Luxury / Low-Floor)",
        "name_te": "సిటీ సర్వీసులు (మెట్రో ఎక్స్‌ప్రెస్ / లగ్జరీ)",
        "ac": False,
        "tier": "Urban Commute",
        "best_for": "Daily urban commuting inside major cities like Vijayawada and Visakhapatnam.",
        "best_for_te": "విజయవాడ, విశాఖపట్నం వంటి నగరాలలో రోజువారీ ప్రయాణాలకు.",
    },
]

HELPLINES: list[dict[str, str]] = [
    {"label": "24/7 APSRTC Helpline", "value": "0866-2570005", "type": "phone"},
    {"label": "Shortcode Helpline", "value": "149", "type": "phone"},
    {"label": "PNBS Vijayawada Enquiry 1", "value": "0866-2523926", "type": "phone"},
    {"label": "PNBS Vijayawada Enquiry 2", "value": "0866-2523928", "type": "phone"},
    {"label": "Online Ticketing & Refunds", "value": "online.support@apsrtconline.in", "type": "email"},
    {"label": "General Enquiries & Feedback", "value": "customercare@apsrtconline.in", "type": "email"},
]

PORTALS: list[dict[str, str]] = [
    {"name": "APSRTC Online Booking", "url": "https://www.apsrtconline.in", "desc": "Official ticket reservation & service lookup"},
    {"name": "APSRTC Official Portal", "url": "https://apsrtc.ap.gov.in", "desc": "Corporation info, depots & enquiry numbers"},
    {"name": "APSRTC Live Track (Play Store)", "url": "https://play.google.com/store/apps/details?id=com.apsrtc.livetrack", "desc": "Official Android app for live bus tracking"},
    {"name": "redBus Live Tracking", "url": "https://www.redbus.in", "desc": "Partner tracking by service / vehicle number"},
    {"name": "AbhiBus Live Tracking", "url": "https://www.abhibus.com", "desc": "Partner tracking & APSRTC bookings"},
]

OPEN_DATA_FEEDS: list[dict[str, str]] = [
    {"name": "Mobility Database (Feed: mdb-3050)", "url": "https://mobilitydatabase.org/", "desc": "Cataloged static GTFS routes, stops & schedules"},
    {"name": "reclaimchennai/apsrtc (GitHub)", "url": "https://github.com/reclaimchennai/apsrtc", "desc": "Community GTFS & GTFS-RT wrapper samples"},
    {"name": "Neo2308/apsrtc-gtfs (GitHub)", "url": "https://github.com/Neo2308/apsrtc-gtfs", "desc": "Community static GTFS schedule dataset"},
]


def get_apsrtc_info() -> dict[str, Any]:
    return {
        "services": BUS_SERVICES,
        "helplines": HELPLINES,
        "portals": PORTALS,
        "open_data_feeds": OPEN_DATA_FEEDS,
        "note": (
            "APSRTC does not provide a single open, unauthenticated public live-GPS API for every bus. "
            "Use the GTFS / GTFS-RT Connector below to plug in an authorized static GTFS ZIP or JSON/GTFS-RT "
            "VehiclePositions endpoint when available."
        ),
    }
