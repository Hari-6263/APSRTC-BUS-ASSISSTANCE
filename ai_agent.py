"""
Multilingual (English, Telugu, Hindi, Tamil, Kannada, Malayalam) Agentic Voice AI
for APSRTC Bus Assistance.
Uses Google Gemini API when GEMINI_API_KEY is configured in environment / .env,
and seamlessly falls back to a built-in multilingual live-data agent otherwise.
"""

from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from simulation import BusSimulation


def load_dotenv_file(env_path: Path) -> None:
    """Minimal .env loader using Python standard library only."""
    if not env_path.exists():
        return
    try:
        for raw_line in env_path.read_text(encoding="utf-8").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip().strip('"').strip("'")
            if key and key not in os.environ:
                os.environ[key] = val
    except OSError:
        pass


SUPPORTED_LANGUAGES: dict[str, dict[str, str]] = {
    "en": {"name": "English", "native": "English", "bcp47": "en-IN"},
    "te": {"name": "Telugu", "native": "తెలుగు", "bcp47": "te-IN"},
    "hi": {"name": "Hindi", "native": "हिन्दी", "bcp47": "hi-IN"},
    "ta": {"name": "Tamil", "native": "தமிழ்", "bcp47": "ta-IN"},
    "kn": {"name": "Kannada", "native": "ಕನ್ನಡ", "bcp47": "kn-IN"},
    "ml": {"name": "Malayalam", "native": "മലയാളം", "bcp47": "ml-IN"},
}

SCRIPT_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("te", re.compile(r"[\u0C00-\u0C7F]")),
    ("hi", re.compile(r"[\u0900-\u097F]")),
    ("ta", re.compile(r"[\u0B80-\u0BFF]")),
    ("kn", re.compile(r"[\u0C80-\u0CFF]")),
    ("ml", re.compile(r"[\u0D00-\u0D7F]")),
]

CITY_ALIASES = {
    "vijayawada": ["vijayawada", "bezawada", "vja", "pnbs", "gannavaram", "benz", "poranki", "mangalagiri", "విజయవాడ", "విజయ", "विजयवाड़ा", "விஜயவாடா", "ವಿಜಯವಾಡ", "വിജയവാഡ"],
    "visakhapatnam": ["visakhapatnam", "vizag", "vskp", "dwaraka", "rushikonda", "bheemili", "gajuwaka", "anakapalle", "simhachalam", "విశాఖ", "వైజాగ్", "विशाखापट्टनम", "விசாகப்பட்டினம்", "ವಿಶಾಖಪಟ್ಟಣ", "വിശാഖപട്ടണം"],
    "guntur": ["guntur", "gnt", "tenali", "amaravati", "lodge", "గుంటూరు", "తెనాలి", "అమరావతి", "गुंटूर", "குண்டூர்", "ಗುಂಟೂರು", "ഗുണ്ടൂർ"],
    "tirupati": ["tirupati", "tirumala", "tpt", "alipiri", "renigunta", "chandragiri", "srikalahasti", "తిరుపతి", "అలిపిరి", "तिरुपति", "திருப்பதி", "ತಿರುಪತಿ", "തിരുപ്പതി"],
    "nellore": ["nellore", "nlr", "gudur", "kavali", "నెల్లూరు", "నేల్లూర్", "नेल्लोर", "நெல்லூர்", "ನೆಲ್ಲೂರು", "നെല്ലൂർ"],
    "kurnool": ["kurnool", "knl", "nandyal", "కర్నూలు", "నంద్యాల", "कुरनूल", "கர்னூல்", "ಕರ್ನೂಲ್", "കർണൂൽ"],
    "rajahmundry": ["rajahmundry", "rjy", "kakinada", "kkd", "samalkot", "dowleswaram", "రాజమండ్రి", "కాకినాడ", "राजमहेंद्री", "ராஜமுந்திரி", "ರಾಜಮಂಡ್ರಿ", "രാജമുണ്ട്രി"],
}


def detect_language(text: str, preferred: str = "en") -> str:
    """Auto-detect script language (TE/HI/TA/KN/ML) or fall back to selected language."""
    for code, pattern in SCRIPT_PATTERNS:
        if pattern.search(text or ""):
            return code
    return preferred if preferred in SUPPORTED_LANGUAGES else "en"


def _match_city(text: str) -> str | None:
    q = text.lower()
    for city_id, aliases in CITY_ALIASES.items():
        if any(a in q for a in aliases):
            return city_id
    return None


def _match_bus_or_stop(
    text: str, buses: list[dict[str, Any]], stops: list[dict[str, Any]]
) -> tuple[dict[str, Any] | None, dict[str, Any] | None]:
    q = text.lower()
    matched_stop = None
    for s in stops:
        if s["name"].lower() in q or s["name_te"] in text or s["id"] in q:
            matched_stop = s
            break
    if not matched_stop:
        for s in stops:
            words = [w for w in re.split(r"[\s()\-]+", s["name"].lower()) if len(w) >= 4]
            if any(w in q for w in words):
                matched_stop = s
                break

    matched_bus = None
    for b in buses:
        if b["route_code"].lower() in q or b["id"].lower() in q:
            matched_bus = b
            break
    if not matched_bus and matched_stop:
        for b in buses:
            if b["next_stop_id"] == matched_stop["id"] or matched_stop["id"] in b.get("stops", []):
                matched_bus = b
                break
    return matched_bus, matched_stop


def _rush_label(rush: str, lang: str) -> str:
    labels = {
        "low": {
            "en": "Low Rush (seats available)",
            "te": "తక్కువ రద్దీ (సీట్లు ఉన్నాయి)",
            "hi": "कम भीड़ (सीटें उपलब्ध हैं)",
            "ta": "குறைந்த கூட்டம் (இருக்கைகள் உள்ளன)",
            "kn": "ಕಡಿಮೆ ದಟ್ಟಣೆ (ಆಸನಗಳು ಲಭ್ಯವಿವೆ)",
            "ml": "കുറഞ്ഞ തിരക്ക് (സീറ്റുകൾ ലഭ്യമാണ്)",
        },
        "moderate": {
            "en": "Moderate Rush (limited seats)",
            "te": "మధ్యస్థ రద్దీ (పరిమిత సీట్లు)",
            "hi": "मध्यम भीड़ (सीमित सीटें)",
            "ta": "மிதமான கூட்டம் (குறைவான இருக்கைகள்)",
            "kn": "ಮಧ್ಯಮ ದಟ್ಟಣೆ (ಸೀಮಿತ ಆಸನಗಳು)",
            "ml": "മിതമായ തിരക്ക് (പരിമിതമായ സീറ്റുകൾ)",
        },
        "high": {
            "en": "High Rush (expect crowd)",
            "te": "అధిక రద్దీ (రద్దీ ఎక్కువగా ఉంది)",
            "hi": "अधिक भीड़ (भीड़ की संभावना)",
            "ta": "அதிக கூட்டம் (நெரிசல் இருக்கும்)",
            "kn": "ಹೆಚ್ಚಿನ ದಟ್ಟಣೆ (ಜನಸಂದಣಿ ಇದೆ)",
            "ml": "കൂടിയ തിരക്ക് (തിരക്ക് കൂടുതലാണ്)",
        },
    }
    return labels.get(rush, labels["low"]).get(lang, labels.get(rush, labels["low"])["en"])


def _call_gemini(
    api_key: str,
    model: str,
    message: str,
    language: str,
    state: dict[str, Any],
    tracked_bus_id: str | None,
) -> dict[str, Any] | None:
    lang_meta = SUPPORTED_LANGUAGES.get(language, SUPPORTED_LANGUAGES["en"])
    compact_buses = [
        {
            "id": b["id"],
            "route": b["route_code"],
            "city": b["city"],
            "name": b["route_name"],
            "next_stop": b["next_stop_name"],
            "eta_min": b["eta_user_min"] if b["distance_km"] is not None else b["eta_min"],
            "rush": b["rush"],
            "seats": b["seats_available"],
            "delay_min": b["delay_min"],
            "diverted": b["diverted"],
        }
        for b in state["buses"][:16]
    ]

    system_prompt = (
        "You are the APSRTC Bus Assistance multilingual Agentic Voice AI for Andhra Pradesh citizens.\n"
        f"Respond strictly in natural, simple {lang_meta['name']} ({lang_meta['native']}) suitable for voice output.\n"
        "Keep replies concise (2-3 short sentences).\n"
        "Use ONLY the live bus JSON data provided below—do not invent bus numbers or ETAs.\n"
        f"Total live buses: {state.get('total_fleet', len(state['buses']))} across {state.get('total_routes', 0)} routes.\n"
        f"Currently tracked bus id: {tracked_bus_id or 'none'}.\n"
        f"Live buses sample: {json.dumps(compact_buses, ensure_ascii=False)}\n"
        'Return ONLY valid JSON with keys: {"reply": string, "action": "focus_bus"|"track_bus"|"missed_bus"|"show_nearest"|"none", "busId": string|null}.'
    )

    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    payload = {
        "system_instruction": {"parts": [{"text": system_prompt}]},
        "contents": [{"role": "user", "parts": [{"text": message}]}],
        "generationConfig": {
            "temperature": 0.3,
            "maxOutputTokens": 350,
            "responseMimeType": "application/json",
        },
    }

    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
        text = raw["candidates"][0]["content"]["parts"][0]["text"].strip()
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)
        parsed = json.loads(text)
        reply = str(parsed.get("reply", "")).strip()
        if not reply:
            return None
        return {
            "reply": reply,
            "language": language,
            "action": parsed.get("action", "none"),
            "busId": parsed.get("busId"),
            "provider": f"gemini ({model})",
        }
    except urllib.error.HTTPError as exc:
        print(f"[APSRTC AI] Gemini HTTP {exc.code} — falling back to built-in agent")
        return None
    except (urllib.error.URLError, KeyError, IndexError, ValueError, TimeoutError) as exc:
        print(f"[APSRTC AI] Gemini fallback ({type(exc).__name__})")
        return None


def _fmt_reply(lang: str, key: str, **kw: Any) -> str:
    """Natural multilingual templates for all 6 supported languages."""
    t: dict[str, dict[str, str]] = {
        "greeting": {
            "en": "Namaskaram! I'm monitoring {fleet} live APSRTC buses across {routes} routes. Ask me 'Where is my bus?', 'Is it crowded?', 'Any delays?', or 'I missed my bus'.",
            "te": "నమస్కారం! ప్రస్తుతం {fleet} లైవ్ APSRTC బస్సులు {routes} రూట్లలో నడుస్తున్నాయి. 'నా బస్సు ఎక్కడ ఉంది?', 'రద్దీ ఎంత?', లేదా 'నా బస్సు మిస్ అయ్యాను' అని అడగండి.",
            "hi": "नमस्कार! मैं {routes} रूटों पर {fleet} लाइव APSRTC बसों की निगरानी कर रहा हूँ। पूछें: 'मेरी बस कहाँ है?', 'भीड़ कैसी है?', या 'मेरी बस छूट गई'।",
            "ta": "வணக்கம்! {routes} வழித்தடங்களில் {fleet} நேரலை APSRTC பேருந்துகளைக் கண்காணிக்கிறேன். 'என் பேருந்து எங்கே?', 'கூட்டம் எப்படி?' அல்லது 'பேருந்து தவறிவிட்டது' என்று கேளுங்கள்.",
            "kn": "ನಮಸ್ಕಾರ! {routes} ಮಾರ್ಗಗಳಲ್ಲಿ {fleet} ಲೈವ್ APSRTC ಬಸ್ಸುಗಳನ್ನು ಮೇಲ್ವಿಚಾರಣೆ ಮಾಡುತ್ತಿದ್ದೇನೆ. 'ನನ್ನ ಬಸ್ ಎಲ್ಲಿದೆ?', 'ದಟ್ಟಣೆ ಹೇಗಿದೆ?' ಅಥವಾ 'ಬಸ್ ತಪ್ಪಿತು' ಎಂದು ಕೇಳಿ.",
            "ml": "നമസ്കാരം! {routes} റൂട്ടുകളിലായി {fleet} ലൈവ് APSRTC ബസുകൾ ഞാൻ നിരീക്ഷിക്കുന്നുണ്ട്. 'എന്റെ ബസ് എവിടെയാണ്?', 'തിരക്ക് എങ്ങനെയുണ്ട്?' അല്ലെങ്കിൽ 'ബസ് നഷ്ടപ്പെട്ടു' എന്ന് ചോദിക്കുക.",
        },
        "count": {
            "en": "There are {fleet} live APSRTC buses across {routes} routes and {stops} stops. {low} buses have Low rush and {high} have High rush right now.",
            "te": "ప్రస్తుతం {fleet} లైవ్ APSRTC బస్సులు {routes} రూట్లు, {stops} స్టాప్‌లలో నడుస్తున్నాయి. {low} బస్సుల్లో తక్కువ రద్దీ, {high} బస్సుల్లో అధిక రద్దీ ఉంది.",
            "hi": "अभी {routes} रूटों और {stops} स्टॉप पर {fleet} लाइव APSRTC बसें चल रही हैं। {low} बसों में कम भीड़ और {high} बसों में अधिक भीड़ है।",
            "ta": "தற்போது {routes} வழித்தடங்கள் மற்றும் {stops} நிறுத்தங்களில் {fleet} நேரலை APSRTC பேருந்துகள் இயங்குகின்றன. {low} பேருந்துகளில் குறைந்த கூட்டம் உள்ளது.",
            "kn": "ಈಗ {routes} ಮಾರ್ಗಗಳು ಮತ್ತು {stops} ನಿಲ್ದಾಣಗಳಲ್ಲಿ {fleet} ಲೈವ್ APSRTC ಬಸ್ಸುಗಳು ಓಡುತ್ತಿವೆ. {low} ಬಸ್ಸುಗಳಲ್ಲಿ ಕಡಿಮೆ ದಟ್ಟಣೆ ಇದೆ.",
            "ml": "ഇപ്പോൾ {routes} റൂട്ടുകളിലും {stops} സ്റ്റോപ്പുകളിലുമായി {fleet} ലൈവ് APSRTC ബസുകൾ ഓടുന്നുണ്ട്. {low} ബസുകളിൽ കുറഞ്ഞ തിരക്കാണ്.",
        },
        "helpline": {
            "en": "APSRTC 24/7 helpline: 0866-2570005 or 149. PNBS Vijayawada: 0866-2523926 / 0866-2523928. Email: customercare@apsrtconline.in or online.support@apsrtconline.in.",
            "te": "APSRTC 24/7 హెల్ప్‌లైన్: 0866-2570005 లేదా 149. పీఎన్‌బీఎస్ విజయవాడ: 0866-2523926 / 0866-2523928. ఈమెయిల్: customercare@apsrtconline.in.",
            "hi": "APSRTC 24/7 हेल्पलाइन: 0866-2570005 या 149। विजयवाड़ा PNBS पूछताछ: 0866-2523926 / 0866-2523928। ईमेल: customercare@apsrtconline.in।",
            "ta": "APSRTC 24/7 உதவி எண்: 0866-2570005 அல்லது 149. விஜயவாடா PNBS: 0866-2523926 / 0866-2523928. மின்னஞ்சல்: customercare@apsrtconline.in.",
            "kn": "APSRTC 24/7 ಸಹಾಯವಾಣಿ: 0866-2570005 ಅಥವಾ 149. ವಿಜಯವಾಡ PNBS: 0866-2523926 / 0866-2523928. ಇಮೇಲ್: customercare@apsrtconline.in.",
            "ml": "APSRTC 24/7 ഹെൽപ്പ്‌ലൈൻ: 0866-2570005 അല്ലെങ്കിൽ 149. വിജയവാഡ PNBS: 0866-2523926 / 0866-2523928. ഇമെയിൽ: customercare@apsrtconline.in.",
        },
        "services": {
            "en": "APSRTC offers Palle Velugu (rural), Express / Saptagiri, Ultra Deluxe, Super Luxury (non-AC), Indra (AC), Garuda / Garuda Plus (AC), Amaravati (multi-axle AC), Vennela (AC sleeper), and City Metro buses.",
            "te": "APSRTC బస్సు రకాలు: పల్లె వెలుగు, ఎక్స్‌ప్రెస్, అల్ట్రా డీలక్స్, సూపర్ లగ్జరీ, ఇంద్ర (AC), గరుడ (AC), అమరావతి (AC), వెన్నెల (AC స్లీపర్), మరియు సిటీ మెట్రో సర్వీసులు.",
            "hi": "APSRTC की प्रमुख सेवाएँ: पल्ले वेलुगु (ग्रामीण), एक्सप्रेस, अल्ट्रा डीलक्स, सुपर लक्ज़री (नॉन-AC), इंद्र (AC), गरुड़ (AC), अमरावती (AC), वेन्नेला (AC स्लीपर), और सिटी मेट्रो बसें।",
            "ta": "APSRTC சேவைகள்: பல்லே வெலுகு, எக்ஸ்பிரஸ், அல்ட்ரா டீலக்ஸ், சூப்பர் லக்ஷரி, இந்திரா (AC), கருடா (AC), அமராவதி (AC), வெண்ணெலா (AC ஸ்லீப்பர்), மற்றும் சிட்டி மெட்ரோ பேருந்துகள்.",
            "kn": "APSRTC ಸೇವೆಗಳು: ಪಲ್ಲೆ ವೆಲುಗು, ಎಕ್ಸ್‌ಪ್ರೆಸ್, ಅಲ್ಟ್ರಾ ಡಿಲಕ್ಸ್, ಸೂಪರ್ ಲಕ್ಸರಿ, ಇಂದ್ರ (AC), ಗರುಡ (AC), ಅಮರಾವತಿ (AC), ವೆನ್ನೆಲ (AC ಸ್ಲೀಪರ್), ಮತ್ತು ಸಿಟಿ ಮೆಟ್ರೋ ಬಸ್ಸುಗಳು.",
            "ml": "APSRTC സർവീസുകൾ: പല്ലെ വെളുഗു, എക്സ്പ്രസ്, അൾട്രാ ഡീലക്സ്, സൂപ്പർ ലക്ഷ്വറി, ഇന്ദ്ര (AC), ഗരുഡ (AC), അമരാവതി (AC), വെന്നെല (AC സ്ലീപ്പർ), സിറ്റി മെട്രോ ബസുകൾ.",
        },
        "where": {
            "en": "Bus {route} ({id}) on {name} is heading to {stop} and arrives in ~{eta} min{delay}. Crowd: {rush} (~{seats} seats free).",
            "te": "మీ బస్సు {route} ({id}) ప్రస్తుతం {stop} వైపు వస్తోంది మరియు సుమారు {eta} నిమిషాల్లో చేరుకుంటుంది{delay}. రద్దీ: {rush} ({seats} సీట్లు ఖాళీ).",
            "hi": "बस {route} ({id}) {stop} की ओर जा रही है और लगभग {eta} मिनट में पहुँचेगी{delay}। भीड़: {rush} ({seats} सीटें खाली)।",
            "ta": "பேருந்து {route} ({id}) {stop} நோக்கிச் செல்கிறது, சுமார் {eta} நிமிடங்களில் வரும்{delay}. கூட்டம்: {rush} ({seats} இருக்கைகள் காலி).",
            "kn": "ಬಸ್ {route} ({id}) {stop} ಕಡೆಗೆ ಬರುತ್ತಿದ್ದು ಸುಮಾರು {eta} ನಿಮಿಷಗಳಲ್ಲಿ ತಲುಪುತ್ತದೆ{delay}. ದಟ್ಟಣೆ: {rush} ({seats} ಆಸನಗಳು ಖಾಲಿ).",
            "ml": "ബസ് {route} ({id}) {stop} ലേക്ക് വരികയാണ്, ഏകദേശം {eta} മിനിറ്റിനുള്ളിൽ എത്തും{delay}. തിരക്ക്: {rush} ({seats} സീറ്റുകൾ ഒഴിവുണ്ട്).",
        },
        "crowd": {
            "en": "Bus {route} ({id}) has {rush} ({occ}% full, ~{seats} seats free).{extra}",
            "te": "బస్సు {route} ({id}) లో ప్రస్తుతం {rush} ({occ}% రద్దీ, {seats} సీట్లు ఖాళీ) ఉంది.{extra}",
            "hi": "बस {route} ({id}) में अभी {rush} ({occ}% भरी है, {seats} सीटें खाली) है।{extra}",
            "ta": "பேருந்து {route} ({id}) இல் தற்போது {rush} ({occ}% நிறைந்துள்ளது, {seats} இருக்கைகள் காலி).{extra}",
            "kn": "ಬಸ್ {route} ({id}) ನಲ್ಲಿ ಈಗ {rush} ({occ}% ತುಂಬಿದೆ, {seats} ಆಸನಗಳು ಖಾಲಿ) ಇದೆ.{extra}",
            "ml": "ബസ് {route} ({id}) ൽ ഇപ്പോൾ {rush} ({occ}% നിറഞ്ഞിരിക്കുന്നു, {seats} സീറ്റുകൾ ഒഴിവുണ്ട്).{extra}",
        },
        "delay": {
            "en": "Route {route} ({id}) is delayed by {delay} min heading to {stop}.{div}",
            "te": "రూట్ {route} ({id}) సుమారు {delay} నిమిషాలు ఆలస్యంగా {stop} వైపు వస్తోంది.{div}",
            "hi": "रूट {route} ({id}) {stop} की ओर जाते समय {delay} मिनट देर से चल रही है।{div}",
            "ta": "வழித்தடம் {route} ({id}) {stop} செல்லும்போது {delay} நிமிடம் தாமதமாகிறது.{div}",
            "kn": "ಮಾರ್ಗ {route} ({id}) {stop} ಕಡೆಗೆ {delay} ನಿಮಿಷ ತಡವಾಗಿ ಬರುತ್ತಿದೆ.{div}",
            "ml": "റൂട്ട് {route} ({id}) {stop} ലേക്ക് {delay} മിനിറ്റ് വൈകിയാണ് എത്തുന്നത്.{div}",
        },
        "on_time": {
            "en": "All APSRTC buses in this view are running on time with no major delays.",
            "te": "ప్రస్తుతం ఈ రూట్లలో అన్ని APSRTC బస్సులు సమయానికే నడుస్తున్నాయి.",
            "hi": "इस व्यू की सभी APSRTC बसें समय पर चल रही हैं, कोई बड़ी देरी नहीं है।",
            "ta": "இப்போது அனைத்து APSRTC பேருந்துகளும் சரியான நேரத்தில் இயங்குகின்றன.",
            "kn": "ಈಗ ಎಲ್ಲಾ APSRTC ಬಸ್ಸುಗಳು ಸಮಯಕ್ಕೆ ಸರಿಯಾಗಿ ಓಡುತ್ತಿವೆ.",
            "ml": "ഇപ്പോൾ എല്ലാ APSRTC ബസുകളും കൃത്യസമയത്ത് ഓടുന്നുണ്ട്.",
        },
        "missed": {
            "en": "No worries! Next available bus is {id} on Route {route}, arriving at {stop} in ~{eta} min. Crowd: {rush}.",
            "te": "పరవాలేదు! తదుపరి బస్సు {id} (రూట్ {route}) {stop} వద్ద సుమారు {eta} నిమిషాల్లో వస్తుంది. రద్దీ: {rush}.",
            "hi": "चिंता न करें! अगली बस {id} (रूट {route}) लगभग {eta} मिनट में {stop} पर पहुँचेगी। भीड़: {rush}।",
            "ta": "கவலைப்பட வேண்டாம்! அடுத்த பேருந்து {id} (வழித்தடம் {route}) சுமார் {eta} நிமிடங்களில் {stop} வந்தடையும். கூட்டம்: {rush}.",
            "kn": "ಚಿಂತಿಸಬೇಡಿ! ಮುಂದಿನ ಬಸ್ {id} (ಮಾರ್ಗ {route}) ಸುಮಾರು {eta} ನಿಮಿಷಗಳಲ್ಲಿ {stop} ತಲುಪುತ್ತದೆ. ದಟ್ಟಣೆ: {rush}.",
            "ml": "വിഷമിക്കേണ്ട! അടുത്ത ബസ് {id} (റൂട്ട് {route}) ഏകദേശം {eta} മിനിറ്റിനുള്ളിൽ {stop} ൽ എത്തും. തിരക്ക്: {rush}.",
        },
        "nearest": {
            "en": "Closest buses are {names}. I've highlighted the top option on the map.",
            "te": "సమీపంలో ఉన్న బస్సులు: {names}. ఉత్తమ బస్సును మ్యాప్‌లో చూపించాను.",
            "hi": "सबसे नज़दीकी बसें हैं: {names}। मैंने सबसे अच्छा विकल्प मैप पर दिखाया है।",
            "ta": "அருகிலுள்ள பேருந்துகள்: {names}. சிறந்த பேருந்தை வரைபடத்தில் காட்டியுள்ளேன்.",
            "kn": "ಹತ್ತಿರದ ಬಸ್ಸುಗಳು: {names}. ಉತ್ತಮ ಆಯ್ಕೆಯನ್ನು ನಕ್ಷೆಯಲ್ಲಿ ತೋರಿಸಿದ್ದೇನೆ.",
            "ml": "അടുത്തുള്ള ബസുകൾ: {names}. മികച്ച ബസ് മാപ്പിൽ കാണിച്ചിട്ടുണ്ട്.",
        },
    }
    template = t[key].get(lang, t[key]["en"])
    return template.format(**kw)


def _builtin_agent(
    sim: BusSimulation,
    message: str,
    language: str,
    state: dict[str, Any],
    city: str | None,
    tracked_bus_id: str | None,
) -> dict[str, Any]:
    q = (message or "").lower().strip()
    all_state = sim.get_state(city="all")
    buses = state["buses"] if state["buses"] else all_state["buses"]

    mentioned_city = _match_city(message)
    search_buses = [b for b in all_state["buses"] if b["city"] == mentioned_city] if mentioned_city else buses

    matched_bus, matched_stop = _match_bus_or_stop(message, all_state["buses"], all_state["stops"])
    tracked_bus = next((b for b in all_state["buses"] if b["id"] == tracked_bus_id), None)
    bus = matched_bus or (search_buses[0] if mentioned_city and search_buses else None) or tracked_bus or buses[0]

    eta_val = bus["eta_user_min"] if bus.get("distance_km") is not None else bus["eta_min"]
    stop_name = bus["next_stop_name_te"] if language == "te" else bus["next_stop_name"]
    rush_txt = _rush_label(bus["rush"], language)

    is_greeting = q in {
        "hi", "hello", "hey", "namaskaram", "namaste", "help",
        "హాయ్", "నమస్కారం", "नमस्ते", "नमस्कार", "வணக்கம்", "ನಮಸ್ಕಾರ", "നമസ്കാരം",
    }
    is_helpline = any(w in q for w in [
        "helpline", "support", "customer care", "phone", "number", "complaint", "refund", "email", "contact", "149",
        "హెల్ప్", "నంబర్", "ఫోన్", "हेल्पलाइन", "नंबर", "उதவி", "உதவி", "ಸಹಾಯ", "ഹെൽപ്പ്",
    ])
    is_service_type = any(w in q for w in [
        "garuda", "amaravati", "palle velugu", "vennela", "indra", "super luxury", "ultra deluxe", "bus type", "service", "sleeper",
        "గరుడ", "అమరావతి", "పల్లె వెలుగు", "వెన్నెల", "ఇంద్ర", "गरुड़", "अमरावती", "கருடா", "ಗರುಡ", "ഗരുഡ",
    ])
    is_count = any(w in q for w in [
        "how many", "total bus", "all bus", "list route", "cities",
        "ఎన్ని", "మొత్తం", "कितनी", "எத்தனை", "ಎಷ್ಟು", "എത്ര",
    ])
    is_missed = any(w in q for w in [
        "miss", "missed", "left", "gone", "ayyanu",
        "మిస్", "పోయింది", "छूट", "தவறி", "ತಪ್ಪಿ", "നഷ്ട",
    ])
    is_crowd = any(w in q for w in [
        "crowd", "rush", "seat", "full", "busy", "less crowd", "empty",
        "రద్దీ", "సీట్లు", "ఖాళీ", "भीड़", "सीट", "கூட்டம்", "இருக்கை", "ದಟ್ಟಣೆ", "ಆಸನ", "തിരക്ക്", "സീറ്റ്",
    ])
    is_delay = any(w in q for w in [
        "delay", "late", "divert", "route change", "alasyam",
        "ఆలస్యం", "లేట్", "देर", "தாமத", "ತಡ", "വൈക",
    ])
    is_nearest = any(w in q for w in [
        "near", "nearest", "closest", "daggara",
        "దగ్గర", "సమీప", "नज़दीक", "पास", "அருகில்", "ಹತ್ತಿರ", "അടുത്ത",
    ])

    if is_greeting:
        return {
            "reply": _fmt_reply(language, "greeting", fleet=all_state["total_fleet"], routes=all_state["total_routes"]),
            "language": language, "action": "none", "busId": None, "provider": "built-in",
        }

    if is_helpline:
        return {
            "reply": _fmt_reply(language, "helpline"),
            "language": language, "action": "none", "busId": None, "provider": "built-in",
        }

    if is_service_type:
        return {
            "reply": _fmt_reply(language, "services"),
            "language": language, "action": "none", "busId": None, "provider": "built-in",
        }

    if is_count:
        low_count = sum(1 for b in all_state["buses"] if b["rush"] == "low")
        high_count = sum(1 for b in all_state["buses"] if b["rush"] == "high")
        return {
            "reply": _fmt_reply(
                language, "count",
                fleet=all_state["total_fleet"],
                routes=all_state["total_routes"],
                stops=all_state["total_stops"],
                low=low_count,
                high=high_count,
            ),
            "language": language, "action": "show_nearest", "busId": buses[0]["id"], "provider": "built-in",
        }

    if is_missed:
        res = sim.find_next_bus(bus_id=bus["id"], city=city)
        nb = res["next_bus"]
        nb_stop = nb["next_stop_name_te"] if language == "te" else nb["next_stop_name"]
        reply = (
            res["message_en"] if language == "en"
            else res["message_te"] if language == "te"
            else _fmt_reply(
                language, "missed",
                id=nb["id"],
                route=nb["route_code"],
                stop=nb_stop,
                eta=nb["eta_min"] + 2,
                rush=_rush_label(nb["rush"], language),
            )
        )
        return {
            "reply": reply,
            "language": language, "action": "track_bus", "busId": nb["id"], "stopId": nb["next_stop_id"], "provider": "built-in",
        }

    if is_delay:
        delayed = [b for b in search_buses if b["delay_min"] > 0 or b["diverted"]]
        if delayed:
            d = delayed[0]
            d_stop = d["next_stop_name_te"] if language == "te" else d["next_stop_name"]
            div = f" {d['diversion_note_te'] if language == 'te' else d['diversion_note_en']}" if d["diverted"] else ""
            return {
                "reply": _fmt_reply(language, "delay", route=d["route_code"], id=d["id"], delay=d["delay_min"], stop=d_stop, div=div),
                "language": language, "action": "focus_bus", "busId": d["id"], "provider": "built-in",
            }
        return {
            "reply": _fmt_reply(language, "on_time"),
            "language": language, "action": "show_nearest", "busId": bus["id"], "provider": "built-in",
        }

    if is_crowd:
        less_crowded = [b for b in search_buses if b["id"] != bus["id"] and b["rush"] != "high"]
        alt = less_crowded[0] if less_crowded else None
        extra = ""
        if bus["rush"] == "high" and alt:
            extra = (
                f" Recommended: {alt['route_code']} ({alt['eta_min']} min, {_rush_label(alt['rush'], language)})."
                if language == "en"
                else f" {alt['route_code']} ({alt['eta_min']} min, {_rush_label(alt['rush'], language)})"
            )
        return {
            "reply": _fmt_reply(
                language, "crowd",
                route=bus["route_code"], id=bus["id"], rush=rush_txt,
                occ=bus["occupancy_pct"], seats=bus["seats_available"], extra=extra,
            ),
            "language": language, "action": "focus_bus", "busId": bus["id"], "provider": "built-in",
        }

    if is_nearest or (mentioned_city and not matched_bus and not matched_stop):
        top = search_buses[:2]
        names = ", ".join(f"{b['route_code']} ({b['eta_min']} min)" for b in top)
        return {
            "reply": _fmt_reply(language, "nearest", names=names),
            "language": language, "action": "focus_bus", "busId": top[0]["id"], "provider": "built-in",
        }

    delay_txt = f" (+{bus['delay_min']} min)" if bus["delay_min"] > 0 else ""
    return {
        "reply": _fmt_reply(
            language, "where",
            route=bus["route_code"], id=bus["id"], name=bus["route_name"],
            stop=stop_name, eta=eta_val, delay=delay_txt,
            rush=rush_txt, seats=bus["seats_available"],
        ),
        "language": language,
        "action": "track_bus",
        "busId": bus["id"],
        "stopId": matched_stop["id"] if matched_stop else bus["next_stop_id"],
        "provider": "built-in",
    }


def handle_chat(
    sim: BusSimulation,
    message: str,
    preferred_lang: str = "en",
    city: str | None = None,
    lat: float | None = None,
    lng: float | None = None,
    tracked_bus_id: str | None = None,
) -> dict[str, Any]:
    language = detect_language(message, preferred_lang)
    state = sim.get_state(city=city, lat=lat, lng=lng)

    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    model = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash").strip() or "gemini-3.8-flash"

    if api_key:
        gem = _call_gemini(api_key, model, message, language, state, tracked_bus_id)
        if gem and gem.get("reply"):
            return gem

    return _builtin_agent(sim, message, language, state, city, tracked_bus_id)
