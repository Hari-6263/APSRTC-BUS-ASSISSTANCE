"""
APSRTC live bus simulation engine.
Models a comprehensive Andhra Pradesh network across 7 major regions
(Vijayawada, Visakhapatnam, Guntur, Tirupati, Nellore, Kurnool, Rajahmundry)
plus intercity Garuda / Amaravati Express routes — 34 stops, 15 routes, 28 live buses.
"""

from __future__ import annotations

import math
import threading
import time
from copy import deepcopy
from typing import Any


def haversine_km(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Great-circle distance between two coordinates in kilometers."""
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def interpolate(a: dict[str, Any], b: dict[str, Any], t: float) -> tuple[float, float]:
    return (
        a["lat"] + (b["lat"] - a["lat"]) * t,
        a["lng"] + (b["lng"] - a["lng"]) * t,
    )


CITIES: list[dict[str, Any]] = [
    {"id": "vijayawada", "name": "Vijayawada", "name_te": "విజయవాడ", "center": [16.5062, 80.6480], "zoom": 12},
    {"id": "visakhapatnam", "name": "Visakhapatnam", "name_te": "విశాఖపట్నం", "center": [17.7231, 83.3013], "zoom": 12},
    {"id": "guntur", "name": "Guntur", "name_te": "గుంటూరు", "center": [16.3067, 80.4365], "zoom": 12},
    {"id": "tirupati", "name": "Tirupati", "name_te": "తిరుపతి", "center": [13.6288, 79.4192], "zoom": 12},
    {"id": "nellore", "name": "Nellore", "name_te": "నెల్లూరు", "center": [14.4426, 79.9865], "zoom": 12},
    {"id": "kurnool", "name": "Kurnool", "name_te": "కర్నూలు", "center": [15.8281, 78.0373], "zoom": 12},
    {"id": "rajahmundry", "name": "Rajahmundry", "name_te": "రాజమండ్రి", "center": [17.0005, 81.8040], "zoom": 11},
    {"id": "intercity", "name": "Intercity Express", "name_te": "ఇంటర్‌సిటీ ఎక్స్‌ప్రెస్", "center": [15.9, 80.6], "zoom": 7},
]

STOPS: list[dict[str, Any]] = [
    # Vijayawada & feeders
    {"id": "pnbs", "city": "vijayawada", "name": "Pandit Nehru Bus Station", "name_te": "పండిట్ నెహ్రూ బస్ స్టేషన్", "lat": 16.5090, "lng": 80.6194, "zone": "hub"},
    {"id": "benz", "city": "vijayawada", "name": "Benz Circle", "name_te": "బెంజ్ సర్కిల్", "lat": 16.4976, "lng": 80.6548, "zone": "city"},
    {"id": "auto", "city": "vijayawada", "name": "Auto Nagar", "name_te": "ఆటో నగర్", "lat": 16.4958, "lng": 80.6820, "zone": "city"},
    {"id": "poranki", "city": "vijayawada", "name": "Poranki", "name_te": "పోరంకి", "lat": 16.4799, "lng": 80.7082, "zone": "suburb"},
    {"id": "kankipadu", "city": "vijayawada", "name": "Kankipadu", "name_te": "కంకిపాడు", "lat": 16.4470, "lng": 80.7689, "zone": "rural"},
    {"id": "ramavarappadu", "city": "vijayawada", "name": "Ramavarappadu", "name_te": "రామవరప్పాడు", "lat": 16.5263, "lng": 80.6744, "zone": "city"},
    {"id": "gannavaram", "city": "vijayawada", "name": "Gannavaram (Airport)", "name_te": "గన్నవరం (విమానాశ్రయం)", "lat": 16.5356, "lng": 80.7999, "zone": "rural"},
    {"id": "kanakadurga", "city": "vijayawada", "name": "Kanaka Durga Temple", "name_te": "కనకదుర్గ అమ్మవారి గుడి", "lat": 16.5150, "lng": 80.6054, "zone": "city"},
    {"id": "ibrahimpatnam", "city": "vijayawada", "name": "Ibrahimpatnam", "name_te": "ఇబ్రహీంపట్నం", "lat": 16.5912, "lng": 80.5280, "zone": "rural"},
    {"id": "mangalagiri", "city": "vijayawada", "name": "Mangalagiri", "name_te": "మంగళగిరి", "lat": 16.4307, "lng": 80.5681, "zone": "rural"},

    # Visakhapatnam
    {"id": "dwaraka", "city": "visakhapatnam", "name": "Dwaraka Bus Station", "name_te": "ద్వారకా బస్ స్టేషన్", "lat": 17.7248, "lng": 83.3075, "zone": "hub"},
    {"id": "rkbeach", "city": "visakhapatnam", "name": "RK Beach", "name_te": "ఆర్‌కే బీచ్", "lat": 17.7143, "lng": 83.3237, "zone": "city"},
    {"id": "mvp", "city": "visakhapatnam", "name": "MVP Colony", "name_te": "ఎంవీపీ కాలనీ", "lat": 17.7416, "lng": 83.3375, "zone": "city"},
    {"id": "rushikonda", "city": "visakhapatnam", "name": "Rushikonda", "name_te": "రుషికొండ", "lat": 17.7825, "lng": 83.3852, "zone": "suburb"},
    {"id": "bheemili", "city": "visakhapatnam", "name": "Bheemunipatnam", "name_te": "భీమునిపట్నం", "lat": 17.8899, "lng": 83.4525, "zone": "rural"},
    {"id": "nad", "city": "visakhapatnam", "name": "NAD Junction", "name_te": "ఎన్‌ఏడీ జంక్షన్", "lat": 17.7453, "lng": 83.2323, "zone": "city"},
    {"id": "gajuwaka", "city": "visakhapatnam", "name": "Gajuwaka", "name_te": "గాజువాక", "lat": 17.6868, "lng": 83.2089, "zone": "suburb"},
    {"id": "anakapalle", "city": "visakhapatnam", "name": "Anakapalle", "name_te": "అనకాపల్లి", "lat": 17.6913, "lng": 83.0039, "zone": "rural"},
    {"id": "simhachalam", "city": "visakhapatnam", "name": "Simhachalam Temple", "name_te": "సింహాచలం దేవస్థానం", "lat": 17.7664, "lng": 83.2504, "zone": "city"},

    # Guntur
    {"id": "gnt_bs", "city": "guntur", "name": "Guntur NTR Bus Station", "name_te": "గుంటూరు ఎన్టీఆర్ బస్ స్టేషన్", "lat": 16.3005, "lng": 80.4428, "zone": "hub"},
    {"id": "lodge", "city": "guntur", "name": "Lodge Center", "name_te": "లాడ్జ్ సెంటర్", "lat": 16.3069, "lng": 80.4326, "zone": "city"},
    {"id": "chuttugunta", "city": "guntur", "name": "Chuttugunta", "name_te": "చుట్టుగుంట", "lat": 16.3161, "lng": 80.4272, "zone": "city"},
    {"id": "tenali", "city": "guntur", "name": "Tenali", "name_te": "తెనాలి", "lat": 16.2428, "lng": 80.6400, "zone": "rural"},
    {"id": "amaravati", "city": "guntur", "name": "Amaravati", "name_te": "అమరావతి", "lat": 16.5729, "lng": 80.3575, "zone": "rural"},

    # Tirupati
    {"id": "tpt_bs", "city": "tirupati", "name": "Tirupati Central Bus Station", "name_te": "తిరుపతి సెంట్రల్ బస్ స్టేషన్", "lat": 13.6285, "lng": 79.4235, "zone": "hub"},
    {"id": "svu", "city": "tirupati", "name": "SV University", "name_te": "ఎస్‌వీ యూనివర్సిటీ", "lat": 13.6299, "lng": 79.4024, "zone": "city"},
    {"id": "alipiri", "city": "tirupati", "name": "Alipiri", "name_te": "అలిపిరి", "lat": 13.6531, "lng": 79.4063, "zone": "city"},
    {"id": "chandragiri", "city": "tirupati", "name": "Chandragiri", "name_te": "చంద్రగిరి", "lat": 13.5844, "lng": 79.3177, "zone": "rural"},
    {"id": "renigunta", "city": "tirupati", "name": "Renigunta (Airport)", "name_te": "రేణిగుంట", "lat": 13.6352, "lng": 79.5060, "zone": "suburb"},
    {"id": "srikalahasti", "city": "tirupati", "name": "Srikalahasti", "name_te": "శ్రీకాళహస్తి", "lat": 13.7510, "lng": 79.7042, "zone": "rural"},

    # Nellore
    {"id": "nlr_bs", "city": "nellore", "name": "Nellore RTC Bus Station", "name_te": "నెల్లూరు ఆర్టీసీ బస్ స్టేషన్", "lat": 14.4426, "lng": 79.9865, "zone": "hub"},
    {"id": "pogathota", "city": "nellore", "name": "Pogathota", "name_te": "పోగతోట", "lat": 14.4519, "lng": 79.9922, "zone": "city"},
    {"id": "gudur", "city": "nellore", "name": "Gudur", "name_te": "గూడూరు", "lat": 14.1463, "lng": 79.8504, "zone": "rural"},
    {"id": "kavali", "city": "nellore", "name": "Kavali", "name_te": "కావలి", "lat": 14.9132, "lng": 79.9930, "zone": "rural"},

    # Kurnool
    {"id": "knl_bs", "city": "kurnool", "name": "Kurnool New Bus Station", "name_te": "కర్నూలు కొత్త బస్ స్టేషన్", "lat": 15.8281, "lng": 78.0373, "zone": "hub"},
    {"id": "rajvihar", "city": "kurnool", "name": "Raj Vihar Center", "name_te": "రాజ్ విహార్ సెంటర్", "lat": 15.8256, "lng": 78.0462, "zone": "city"},
    {"id": "nandyal", "city": "kurnool", "name": "Nandyal", "name_te": "నంద్యాల", "lat": 15.4786, "lng": 78.4836, "zone": "rural"},

    # Rajahmundry & Kakinada
    {"id": "rjy_bs", "city": "rajahmundry", "name": "Rajahmundry RTC Complex", "name_te": "రాజమండ్రి ఆర్టీసీ కాంప్లెక్స్", "lat": 17.0005, "lng": 81.8040, "zone": "hub"},
    {"id": "dowleswaram", "city": "rajahmundry", "name": "Dowleswaram", "name_te": "ధవళేశ్వరం", "lat": 16.9426, "lng": 81.7785, "zone": "suburb"},
    {"id": "samalkot", "city": "rajahmundry", "name": "Samalkot", "name_te": "సామర్లకోట", "lat": 17.0531, "lng": 82.1695, "zone": "rural"},
    {"id": "kkd_bs", "city": "rajahmundry", "name": "Kakinada Main BS", "name_te": "కాకినాడ మెయిన్ బస్ స్టేషన్", "lat": 16.9891, "lng": 82.2475, "zone": "hub"},
]

STOP_BY_ID: dict[str, dict[str, Any]] = {s["id"]: s for s in STOPS}

ROUTES: list[dict[str, Any]] = [
    # Vijayawada
    {"id": "r-144", "code": "144", "city": "vijayawada", "name": "PNBS – Benz Circle – Gannavaram Airport", "name_te": "పీఎన్‌బీఎస్ – బెంజ్ సర్కిల్ – గన్నవరం ఎయిర్‌పోర్ట్", "type": "Metro Express", "color": "#0B5ED7", "stops": ["pnbs", "benz", "ramavarappadu", "gannavaram"], "headway_min": 8},
    {"id": "r-222", "code": "222", "city": "vijayawada", "name": "Kanaka Durga Temple – Poranki – Kankipadu", "name_te": "కనకదుర్గ గుడి – పోరంకి – కంకిపాడు", "type": "City Ordinary", "color": "#0F9D58", "stops": ["kanakadurga", "pnbs", "benz", "auto", "poranki", "kankipadu"], "headway_min": 7},
    {"id": "r-101", "code": "101", "city": "vijayawada", "name": "Ibrahimpatnam – PNBS – Mangalagiri", "name_te": "ఇబ్రహీంపట్నం – పీఎన్‌బీఎస్ – మంగళగిరి", "type": "Palle Velugu", "color": "#E67E22", "stops": ["ibrahimpatnam", "kanakadurga", "pnbs", "mangalagiri"], "headway_min": 12},

    # Visakhapatnam
    {"id": "r-900k", "code": "900K", "city": "visakhapatnam", "name": "Dwaraka BS – RK Beach – Bheemunipatnam", "name_te": "ద్వారకా BS – ఆర్‌కే బీచ్ – భీమునిపట్నం", "type": "Metro Luxury", "color": "#0B5ED7", "stops": ["dwaraka", "rkbeach", "mvp", "rushikonda", "bheemili"], "headway_min": 10},
    {"id": "r-400", "code": "400", "city": "visakhapatnam", "name": "Dwaraka BS – NAD – Gajuwaka – Anakapalle", "name_te": "ద్వారకా BS – ఎన్‌ఏడీ – గాజువాక – అనకాపల్లి", "type": "Metro Express", "color": "#0F9D58", "stops": ["dwaraka", "nad", "gajuwaka", "anakapalle"], "headway_min": 9},
    {"id": "r-28", "code": "28", "city": "visakhapatnam", "name": "RK Beach – Dwaraka BS – Simhachalam", "name_te": "ఆర్‌కే బీచ్ – ద్వారకా BS – సింహాచలం", "type": "City Ordinary", "color": "#E67E22", "stops": ["rkbeach", "dwaraka", "nad", "simhachalam"], "headway_min": 11},

    # Guntur
    {"id": "r-350", "code": "350", "city": "guntur", "name": "Guntur NTR BS – Lodge Center – Tenali", "name_te": "గుంటూరు ఎన్టీఆర్ BS – లాడ్జ్ సెంటర్ – తెనాలి", "type": "Express", "color": "#0F9D58", "stops": ["chuttugunta", "lodge", "gnt_bs", "tenali"], "headway_min": 12},
    {"id": "r-308", "code": "308", "city": "guntur", "name": "Guntur NTR BS – Amaravati", "name_te": "గుంటూరు ఎన్టీఆర్ BS – అమరావతి", "type": "Palle Velugu", "color": "#8E44AD", "stops": ["gnt_bs", "lodge", "chuttugunta", "amaravati"], "headway_min": 15},

    # Tirupati
    {"id": "r-202", "code": "202", "city": "tirupati", "name": "Tirupati BS – SVU – Alipiri – Chandragiri", "name_te": "తిరుపతి BS – ఎస్‌వీయూ – అలిపిరి – చంద్రగిరి", "type": "Palle Velugu", "color": "#E67E22", "stops": ["tpt_bs", "svu", "alipiri", "chandragiri"], "headway_min": 10},
    {"id": "r-215", "code": "215", "city": "tirupati", "name": "Tirupati BS – Renigunta – Srikalahasti", "name_te": "తిరుపతి BS – రేణిగుంట – శ్రీకాళహస్తి", "type": "Express", "color": "#0B5ED7", "stops": ["tpt_bs", "renigunta", "srikalahasti"], "headway_min": 14},

    # Nellore
    {"id": "r-505", "code": "505", "city": "nellore", "name": "Kavali – Nellore RTC BS – Gudur", "name_te": "కావలి – నెల్లూరు BS – గూడూరు", "type": "Express", "color": "#0F9D58", "stops": ["kavali", "pogathota", "nlr_bs", "gudur"], "headway_min": 16},

    # Kurnool
    {"id": "r-610", "code": "610", "city": "kurnool", "name": "Kurnool New BS – Raj Vihar – Nandyal", "name_te": "కర్నూలు BS – రాజ్ విహార్ – నంద్యాల", "type": "Express", "color": "#0B5ED7", "stops": ["knl_bs", "rajvihar", "nandyal"], "headway_min": 18},

    # Rajahmundry - Kakinada
    {"id": "r-720", "code": "720", "city": "rajahmundry", "name": "Dowleswaram – Rajahmundry – Kakinada", "name_te": "ధవళేశ్వరం – రాజమండ్రి – కాకినాడ", "type": "Super Luxury", "color": "#8E44AD", "stops": ["dowleswaram", "rjy_bs", "samalkot", "kkd_bs"], "headway_min": 15},

    # Intercity Express Corridors
    {"id": "r-garuda-1", "code": "G-1", "city": "intercity", "name": "Garuda: Vizag – Rajahmundry – Vijayawada", "name_te": "గరుడ: విశాఖ – రాజమండ్రి – విజయవాడ", "type": "Garuda AC", "color": "#C0392B", "stops": ["dwaraka", "rjy_bs", "gannavaram", "pnbs"], "headway_min": 30},
    {"id": "r-amrv-1", "code": "AM-1", "city": "intercity", "name": "Amaravati: Guntur – Nellore – Tirupati", "name_te": "అమరావతి: గుంటూరు – నెల్లూరు – తిరుపతి", "type": "Amaravati AC", "color": "#1F618D", "stops": ["pnbs", "mangalagiri", "gnt_bs", "kavali", "nlr_bs", "renigunta", "tpt_bs"], "headway_min": 35},
]

ROUTE_BY_ID: dict[str, dict[str, Any]] = {r["id"]: r for r in ROUTES}

RUSH_META = {
    "low": {"label": "Low Rush", "label_te": "తక్కువ రద్దీ", "desc": "Seats available", "desc_te": "సీట్లు అందుబాటులో ఉన్నాయి"},
    "moderate": {"label": "Moderate", "label_te": "మధ్యస్థ రద్దీ", "desc": "Limited seats", "desc_te": "పరిమిత సీట్లు"},
    "high": {"label": "High Rush", "label_te": "అధిక రద్దీ", "desc": "Expect crowd", "desc_te": "రద్దీ ఎక్కువగా ఉంది"},
}


class BusSimulation:
    """Thread-safe simulated live APSRTC fleet with proactive agentic alerts."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._last_tick = time.time()
        self._alert_seq = 1
        self.buses: list[dict[str, Any]] = self._initial_buses()
        self.alerts: list[dict[str, Any]] = [
            self._make_alert(
                kind="arrival",
                bus_id="AP-16-Z-0144A",
                route_code="144",
                title_en="Bus 144 approaching Benz Circle",
                title_te="బస్సు 144 బెంజ్ సర్కిల్‌కు చేరుకుంటోంది",
                message_en="Route 144 (AP-16-Z-0144A) is arriving in ~3 min with Low rush — seats available.",
                message_te="రూట్ 144 (AP-16-Z-0144A) సుమారు 3 నిమిషాల్లో వస్తోంది. రద్దీ తక్కువగా ఉంది, సీట్లు ఉన్నాయి.",
            ),
            self._make_alert(
                kind="rush",
                bus_id="AP-16-Z-0222A",
                route_code="222",
                title_en="High rush on Route 222",
                title_te="రూట్ 222లో అధిక రద్దీ",
                message_en="AP-16-Z-0222A is crowded. Consider next bus AP-16-Z-0222B with Low rush.",
                message_te="AP-16-Z-0222A బస్సులో రద్దీ ఎక్కువగా ఉంది. తక్కువ రద్దీ ఉన్న తదుపరి బస్సు AP-16-Z-0222B ను ఎంచుకోండి.",
            ),
            self._make_alert(
                kind="arrival",
                bus_id="AP-31-Z-900K1",
                route_code="900K",
                title_en="Vizag 900K on time",
                title_te="విశాఖ 900K సమయానికే వస్తోంది",
                message_en="Route 900K Metro Luxury heading to MVP Colony with Low rush (29 seats free).",
                message_te="రూట్ 900K మెట్రో లగ్జరీ బస్సు ఎంవీపీ కాలనీ వైపు తక్కువ రద్దీతో వస్తోంది.",
            ),
        ]

    def _bus(
        self,
        bus_id: str,
        route_id: str,
        city: str,
        seg_idx: int,
        seg_t: float,
        direction: int,
        speed: float,
        rush: str,
        occ: int,
        seats: int,
        delay: int = 0,
    ) -> dict[str, Any]:
        return {
            "id": bus_id,
            "route_id": route_id,
            "city": city,
            "seg_idx": seg_idx,
            "seg_t": seg_t,
            "direction": direction,
            "speed_factor": speed,
            "rush": rush,
            "occupancy_pct": occ,
            "delay_min": delay,
            "diverted": False,
            "diversion_note_en": "",
            "diversion_note_te": "",
            "seats_available": seats,
        }

    def _initial_buses(self) -> list[dict[str, Any]]:
        return [
            # Vijayawada (7 buses)
            self._bus("AP-16-Z-0144A", "r-144", "vijayawada", 0, 0.65, 1, 0.055, "low", 36, 28, 0),
            self._bus("AP-16-Z-0144B", "r-144", "vijayawada", 2, 0.30, -1, 0.048, "moderate", 68, 12, 2),
            self._bus("AP-16-Z-0222A", "r-222", "vijayawada", 1, 0.45, 1, 0.050, "high", 92, 2, 4),
            self._bus("AP-16-Z-0222B", "r-222", "vijayawada", 0, 0.20, 1, 0.052, "low", 41, 24, 0),
            self._bus("AP-16-Z-0222C", "r-222", "vijayawada", 4, 0.55, -1, 0.046, "moderate", 64, 15, 1),
            self._bus("AP-16-Z-0101A", "r-101", "vijayawada", 0, 0.50, 1, 0.042, "moderate", 61, 15, 0),
            self._bus("AP-16-Z-0101B", "r-101", "vijayawada", 2, 0.35, -1, 0.044, "low", 33, 30, 0),

            # Visakhapatnam (6 buses)
            self._bus("AP-31-Z-900K1", "r-900k", "visakhapatnam", 1, 0.40, 1, 0.046, "low", 35, 29, 0),
            self._bus("AP-31-Z-900K2", "r-900k", "visakhapatnam", 3, 0.60, -1, 0.044, "high", 89, 4, 5),
            self._bus("AP-31-Z-0400A", "r-400", "visakhapatnam", 0, 0.72, 1, 0.050, "moderate", 67, 13, 1),
            self._bus("AP-31-Z-0400B", "r-400", "visakhapatnam", 2, 0.28, -1, 0.047, "low", 39, 27, 0),
            self._bus("AP-31-Z-0028A", "r-28", "visakhapatnam", 1, 0.25, 1, 0.045, "high", 90, 3, 3),
            self._bus("AP-31-Z-0028B", "r-28", "visakhapatnam", 2, 0.70, -1, 0.043, "low", 44, 23, 0),

            # Guntur (3 buses)
            self._bus("AP-07-Z-0350A", "r-350", "guntur", 1, 0.55, 1, 0.048, "moderate", 64, 14, 1),
            self._bus("AP-07-Z-0350B", "r-350", "guntur", 2, 0.60, -1, 0.044, "low", 37, 26, 0),
            self._bus("AP-07-Z-0308A", "r-308", "guntur", 0, 0.35, 1, 0.040, "low", 29, 32, 0),

            # Tirupati (4 buses)
            self._bus("AP-03-Z-0202A", "r-202", "tirupati", 0, 0.70, 1, 0.045, "low", 40, 25, 0),
            self._bus("AP-03-Z-0202B", "r-202", "tirupati", 2, 0.35, -1, 0.043, "moderate", 66, 13, 2),
            self._bus("AP-03-Z-0215A", "r-215", "tirupati", 0, 0.45, 1, 0.042, "high", 88, 4, 3),
            self._bus("AP-03-Z-0215B", "r-215", "tirupati", 1, 0.65, -1, 0.046, "low", 31, 31, 0),

            # Nellore (2 buses)
            self._bus("AP-26-Z-0505A", "r-505", "nellore", 0, 0.55, 1, 0.038, "low", 42, 24, 0),
            self._bus("AP-26-Z-0505B", "r-505", "nellore", 2, 0.40, -1, 0.040, "moderate", 62, 15, 2),

            # Kurnool (2 buses)
            self._bus("AP-21-Z-0610A", "r-610", "kurnool", 0, 0.40, 1, 0.042, "low", 38, 27, 0),
            self._bus("AP-21-Z-0610B", "r-610", "kurnool", 1, 0.50, -1, 0.036, "high", 87, 5, 4),

            # Rajahmundry - Kakinada (2 buses)
            self._bus("AP-05-Z-0720A", "r-720", "rajahmundry", 0, 0.60, 1, 0.045, "low", 34, 28, 0),
            self._bus("AP-05-Z-0720B", "r-720", "rajahmundry", 2, 0.25, -1, 0.042, "moderate", 65, 14, 1),

            # Intercity Garuda & Amaravati Express (2 buses)
            self._bus("AP-16-G-0001", "r-garuda-1", "intercity", 1, 0.40, 1, 0.028, "low", 45, 22, 0),
            self._bus("AP-07-A-0001", "r-amrv-1", "intercity", 3, 0.30, 1, 0.026, "moderate", 70, 11, 2),
        ]

    def _make_alert(
        self,
        kind: str,
        bus_id: str,
        route_code: str,
        title_en: str,
        title_te: str,
        message_en: str,
        message_te: str,
    ) -> dict[str, Any]:
        alert = {
            "id": self._alert_seq,
            "kind": kind,
            "bus_id": bus_id,
            "route_code": route_code,
            "title_en": title_en,
            "title_te": title_te,
            "message_en": message_en,
            "message_te": message_te,
            "timestamp": time.strftime("%H:%M:%S"),
        }
        self._alert_seq += 1
        return alert

    def push_alert(self, **kwargs: Any) -> dict[str, Any]:
        with self._lock:
            alert = self._make_alert(**kwargs)
            self.alerts.insert(0, alert)
            self.alerts = self.alerts[:20]
            return alert

    def _advance_locked(self) -> None:
        now = time.time()
        dt = min(max(now - self._last_tick, 0.0), 5.0)
        self._last_tick = now
        if dt <= 0.0:
            return

        for bus in self.buses:
            route = ROUTE_BY_ID[bus["route_id"]]
            n_seg = len(route["stops"]) - 1
            if n_seg <= 0:
                continue

            slowdown = 0.65 if bus["delay_min"] >= 5 else 1.0
            bus["seg_t"] += bus["direction"] * bus["speed_factor"] * slowdown * dt

            if bus["seg_t"] >= 1.0:
                if bus["seg_idx"] < n_seg - 1:
                    bus["seg_idx"] += 1
                    bus["seg_t"] -= 1.0
                else:
                    bus["seg_t"] = 1.0
                    bus["direction"] = -1
            elif bus["seg_t"] <= 0.0:
                if bus["seg_idx"] > 0:
                    bus["seg_idx"] -= 1
                    bus["seg_t"] += 1.0
                else:
                    bus["seg_t"] = 0.0
                    bus["direction"] = 1

    def _enrich_bus(
        self, bus: dict[str, Any], user_lat: float | None = None, user_lng: float | None = None
    ) -> dict[str, Any]:
        route = ROUTE_BY_ID[bus["route_id"]]
        stop_ids = route["stops"]
        a_id = stop_ids[bus["seg_idx"]]
        b_id = stop_ids[min(bus["seg_idx"] + 1, len(stop_ids) - 1)]
        stop_a = STOP_BY_ID[a_id]
        stop_b = STOP_BY_ID[b_id]
        lat, lng = interpolate(stop_a, stop_b, bus["seg_t"])

        if bus["direction"] == 1:
            next_stop = stop_b
            dest_stop = STOP_BY_ID[stop_ids[-1]]
            progress = (bus["seg_idx"] + bus["seg_t"]) / max(len(stop_ids) - 1, 1)
        else:
            next_stop = stop_a
            dest_stop = STOP_BY_ID[stop_ids[0]]
            progress = 1.0 - (bus["seg_idx"] + bus["seg_t"]) / max(len(stop_ids) - 1, 1)

        dist_to_next = haversine_km(lat, lng, next_stop["lat"], next_stop["lng"])
        eta_next = max(1, round(dist_to_next / 0.45) + bus["delay_min"])
        if eta_next > 95:
            eta_next = max(5, round(dist_to_next / 1.1) + bus["delay_min"])

        dist_to_user = None
        eta_user = eta_next
        if user_lat is not None and user_lng is not None:
            dist_to_user = round(haversine_km(lat, lng, user_lat, user_lng), 2)
            eta_user = max(1, round(dist_to_user / 0.55) + bus["delay_min"])

        rush_info = RUSH_META[bus["rush"]]
        return {
            "id": bus["id"],
            "route_id": bus["route_id"],
            "route_code": route["code"],
            "route_name": route["name"],
            "route_name_te": route["name_te"],
            "route_type": route["type"],
            "color": route["color"],
            "city": bus["city"],
            "lat": round(lat, 5),
            "lng": round(lng, 5),
            "direction": bus["direction"],
            "progress_pct": round(min(max(progress * 100, 0), 100)),
            "next_stop_id": next_stop["id"],
            "next_stop_name": next_stop["name"],
            "next_stop_name_te": next_stop["name_te"],
            "dest_stop_name": dest_stop["name"],
            "dest_stop_name_te": dest_stop["name_te"],
            "eta_min": eta_next,
            "eta_user_min": eta_user,
            "distance_km": dist_to_user,
            "rush": bus["rush"],
            "rush_label": rush_info["label"],
            "rush_label_te": rush_info["label_te"],
            "rush_desc": rush_info["desc"],
            "rush_desc_te": rush_info["desc_te"],
            "occupancy_pct": bus["occupancy_pct"],
            "seats_available": bus["seats_available"],
            "delay_min": bus["delay_min"],
            "diverted": bus["diverted"],
            "diversion_note_en": bus["diversion_note_en"],
            "diversion_note_te": bus["diversion_note_te"],
            "headway_min": route["headway_min"],
            "stops": stop_ids,
        }

    def get_state(
        self,
        city: str | None = None,
        lat: float | None = None,
        lng: float | None = None,
    ) -> dict[str, Any]:
        with self._lock:
            self._advance_locked()
            enriched_buses = [self._enrich_bus(b, lat, lng) for b in self.buses]
            if city and city != "all":
                routes_out = [deepcopy(r) for r in ROUTES if r["city"] == city]
                buses_out = [b for b in enriched_buses if b["city"] == city]
                route_stop_ids = {sid for r in routes_out for sid in r["stops"]}
                stops_out = [deepcopy(s) for s in STOPS if s["city"] == city or s["id"] in route_stop_ids]
            else:
                buses_out = enriched_buses
                stops_out = deepcopy(STOPS)
                routes_out = deepcopy(ROUTES)

            if lat is not None and lng is not None:
                for s in stops_out:
                    s["distance_km"] = round(haversine_km(lat, lng, s["lat"], s["lng"]), 2)
                stops_out.sort(key=lambda s: s["distance_km"])
                buses_out.sort(key=lambda b: b["distance_km"] if b["distance_km"] is not None else 9999)
            else:
                buses_out.sort(key=lambda b: b["eta_min"])

            return {
                "timestamp": time.strftime("%H:%M:%S"),
                "cities": CITIES,
                "stops": stops_out,
                "routes": routes_out,
                "buses": buses_out,
                "alerts": deepcopy(self.alerts),
                "total_fleet": len(self.buses),
                "total_routes": len(ROUTES),
                "total_stops": len(STOPS),
            }

    def find_next_bus(self, bus_id: str | None = None, route_id: str | None = None, city: str | None = None) -> dict[str, Any]:
        with self._lock:
            self._advance_locked()
            enriched = [self._enrich_bus(b) for b in self.buses]
            target_route = route_id
            missed_bus = None

            if bus_id:
                for b in enriched:
                    if b["id"] == bus_id:
                        missed_bus = b
                        target_route = b["route_id"]
                        break

            same_route = [b for b in enriched if target_route and b["route_id"] == target_route and (not missed_bus or b["id"] != missed_bus["id"])]
            if same_route:
                next_bus = sorted(same_route, key=lambda b: (b["rush"] == "high", b["eta_min"]))[0]
                eta_min = next_bus["eta_min"] + 2
                en = (
                    f"You missed Bus {missed_bus['route_code'] if missed_bus else next_bus['route_code']}. "
                    f"The next available bus is {next_bus['id']} on Route {next_bus['route_code']} "
                    f"({next_bus['route_name']}), arriving in about {eta_min} min at {next_bus['next_stop_name']} "
                    f"with {next_bus['rush_label']} ({next_bus['rush_desc']})."
                )
                te = (
                    f"మీరు బస్సు {missed_bus['route_code'] if missed_bus else next_bus['route_code']} ను మిస్ అయ్యారు. "
                    f"తదుపరి బస్సు {next_bus['id']} (రూట్ {next_bus['route_code']}) "
                    f"సుమారు {eta_min} నిమిషాల్లో {next_bus['next_stop_name_te']} వద్ద వస్తుంది. "
                    f"రద్దీ: {next_bus['rush_label_te']} ({next_bus['rush_desc_te']})."
                )
            else:
                pool = [b for b in enriched if (not city or city == "all" or b["city"] == city) and (not missed_bus or b["id"] != missed_bus["id"])]
                if not pool:
                    pool = enriched
                next_bus = sorted(pool, key=lambda b: (b["rush"] == "high", b["eta_min"]))[0]
                headway = missed_bus["headway_min"] if missed_bus else next_bus["headway_min"]
                en = (
                    f"No worries! The next bus on Route {missed_bus['route_code'] if missed_bus else next_bus['route_code']} "
                    f"is scheduled in ~{headway} min. Meanwhile, alternative Bus {next_bus['id']} "
                    f"(Route {next_bus['route_code']}) reaches {next_bus['next_stop_name']} in {next_bus['eta_min']} min "
                    f"with {next_bus['rush_label']}."
                )
                te = (
                    f"పరవాలేదు! తదుపరి బస్సు సుమారు {headway} నిమిషాల్లో వస్తుంది. "
                    f"ప్రత్యామ్నాయ బస్సు {next_bus['id']} (రూట్ {next_bus['route_code']}) "
                    f"{next_bus['next_stop_name_te']} కు {next_bus['eta_min']} నిమిషాల్లో వస్తుంది ({next_bus['rush_label_te']})."
                )

            alert = self._make_alert(
                kind="missed",
                bus_id=next_bus["id"],
                route_code=next_bus["route_code"],
                title_en=f"Missed bus → Next: Route {next_bus['route_code']}",
                title_te=f"మిస్ అయిన బస్సు → తదుపరి రూట్ {next_bus['route_code']}",
                message_en=en,
                message_te=te,
            )
            self.alerts.insert(0, alert)
            self.alerts = self.alerts[:20]
            return {"next_bus": next_bus, "missed_bus": missed_bus, "message_en": en, "message_te": te, "alert": alert}

    def trigger_event(self, event: str, bus_id: str | None = None) -> dict[str, Any]:
        with self._lock:
            self._advance_locked()
            if event == "reset":
                self.buses = self._initial_buses()
                alert = self._make_alert(
                    kind="arrival",
                    bus_id="AP-16-Z-0144A",
                    route_code="144",
                    title_en="Live fleet status normalized",
                    title_te="బస్సుల స్థితి సాధారణ స్థితికి వచ్చింది",
                    message_en="All 28 APSRTC demo buses are back on regular schedules and routes.",
                    message_te="అన్ని 28 APSRTC డెమో బస్సులు సాధారణ సమయాల్లో మరియు రూట్లలో నడుస్తున్నాయి.",
                )
                self.alerts.insert(0, alert)
                self.alerts = self.alerts[:20]
                return {"ok": True, "alert": alert}

            target = next((b for b in self.buses if b["id"] == bus_id), None) if bus_id else None
            if not target:
                target = self.buses[0]

            route = ROUTE_BY_ID[target["route_id"]]
            enriched = self._enrich_bus(target)

            if event == "delay":
                target["delay_min"] = min(target["delay_min"] + 6, 25)
                alert = self._make_alert(
                    kind="delay",
                    bus_id=target["id"],
                    route_code=route["code"],
                    title_en=f"Delay alert: Route {route['code']} (+{target['delay_min']} min)",
                    title_te=f"ఆలస్యం సమాచారం: రూట్ {route['code']} (+{target['delay_min']} నిమి.)",
                    message_en=f"Traffic reported near {enriched['next_stop_name']}. Bus {target['id']} is now delayed by {target['delay_min']} min.",
                    message_te=f"{enriched['next_stop_name_te']} వద్ద ట్రాఫిక్ కారణంగా బస్సు {target['id']} {target['delay_min']} నిమిషాలు ఆలస్యంగా వస్తుంది.",
                )
            elif event == "route_change":
                target["diverted"] = True
                target["diversion_note_en"] = "Diverted via Inner Ring Road due to road maintenance."
                target["diversion_note_te"] = "రోడ్డు మరమ్మతుల కారణంగా ఇన్నర్ రింగ్ రోడ్ మీదుగా మళ్లించబడింది."
                alert = self._make_alert(
                    kind="route_change",
                    bus_id=target["id"],
                    route_code=route["code"],
                    title_en=f"Route diversion: Route {route['code']}",
                    title_te=f"రూట్ మార్పు: రూట్ {route['code']}",
                    message_en=f"Route {route['code']} ({target['id']}) is diverted via Inner Ring Road. Expected delay ~4 min.",
                    message_te=f"రూట్ {route['code']} ({target['id']}) ఇన్నర్ రింగ్ రోడ్ మీదుగా మళ్లించబడింది. సుమారు 4 నిమిషాలు ఆలస్యం కావచ్చు.",
                )
            elif event == "rush_spike":
                target["rush"] = "high"
                target["occupancy_pct"] = 95
                target["seats_available"] = 1
                alert = self._make_alert(
                    kind="rush",
                    bus_id=target["id"],
                    route_code=route["code"],
                    title_en=f"High rush alert: Route {route['code']}",
                    title_te=f"అధిక రద్దీ అలర్ట్: రూట్ {route['code']}",
                    message_en=f"Bus {target['id']} is now at 95% crowd (High rush). I recommend waiting for the next less-crowded bus.",
                    message_te=f"బస్సు {target['id']} లో రద్దీ 95% కి చేరింది (అధిక రద్దీ). తక్కువ రద్దీ ఉన్న తదుపరి బస్సు కోసం వేచి ఉండండి.",
                )
            else:
                return {"ok": False, "error": f"Unknown event: {event}"}

            self.alerts.insert(0, alert)
            self.alerts = self.alerts[:20]
            return {"ok": True, "alert": alert}
