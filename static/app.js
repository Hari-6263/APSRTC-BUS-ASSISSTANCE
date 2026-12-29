(() => {
  "use strict";

  const LANG_META = {
    en: { bcp47: "en-IN", pill: "EN-IN", label: "English" },
    te: { bcp47: "te-IN", pill: "TE-IN", label: "తెలుగు" },
    hi: { bcp47: "hi-IN", pill: "HI-IN", label: "हिन्दी" },
    ta: { bcp47: "ta-IN", pill: "TA-IN", label: "தமிழ்" },
    kn: { bcp47: "kn-IN", pill: "KN-IN", label: "ಕನ್ನಡ" },
    ml: { bcp47: "ml-IN", pill: "ML-IN", label: "മലയാളം" },
  };

  const I18N = {
    en: {
      brand_tagline: "Travel Smart • Travel Safe • Travel Easily",
      tab_dashboard: "Live Dashboard",
      tab_services: "Services & Helpline",
      tab_impact: "Impact, Why & Plan",
      use_gps: "Use My GPS",
      loc_default: "Showing live simulated APSRTC routes & buses",
      loc_gps_ok: "GPS active — buses sorted by distance from you",
      loc_gps_fail: "GPS unavailable — using selected city view",
      map_title: "Live Bus Tracking Map",
      map_sub: "Tap any bus on the map or list to track it live",
      buses_title: "Nearest Buses & Live Rush",
      buses_sub: "Real-time ETAs, seat availability & missed-bus recovery",
      voice_title: "Voice AI Assistant",
      voice_sub: 'Speak or type in English, తెలుగు, हिन्दी, தமிழ், ಕನ್ನಡ, മലയാളം',
      mic_idle: "Tap to speak in your selected language",
      mic_listening: "Listening... speak now",
      mic_unsupported: "Voice input not supported in this browser — use text chat below",
      send_btn: "Send",
      alerts_title: "Proactive AI Alerts",
      alerts_sub: "Continuous monitoring for delays, arrivals & route changes",
      sim_label: "Test live agent events:",
      sim_delay: "+ Delay",
      sim_divert: "Route Change",
      sim_rush: "High Rush",
      sim_reset: "Reset",
      rush_low: "Low Rush",
      rush_mod: "Moderate",
      rush_high: "High Rush",
      missed_btn: "I Missed It",
      track_btn: "Track Bus",
      tracking_btn: "Tracking",
      stop_track: "Stop",
      map_fallback_note: "Interactive AP Route Feed",
      welcome: "Namaskaram! I am your multilingual APSRTC Voice AI (EN, TE, HI, TA, KN, ML). Ask 'Where is my bus?', 'Is it crowded?', 'Any delays?', or 'I missed my bus'.",
      chat_placeholder: "Ask in any language: Where is my bus?",
      quick_chips: [
        "Where is my bus?",
        "How crowded is it?",
        "I missed my bus",
        "Any delays?",
        "APSRTC helpline number",
      ],
    },
    te: {
      brand_tagline: "తెలివిగా ప్రయాణించండి • సురక్షితంగా ప్రయాణించండి • సులభంగా ప్రయాణించండి",
      tab_dashboard: "లైవ్ డాష్‌బోర్డ్",
      tab_services: "సర్వీసులు & హెల్ప్‌లైన్",
      tab_impact: "ప్రభావం & ప్రణాళిక",
      use_gps: "నా GPS ఉపయోగించండి",
      loc_default: "APSRTC లైవ్ డెమో బస్సులు మరియు రూట్లు చూపిస్తున్నాము",
      loc_gps_ok: "GPS సిద్ధంగా ఉంది — మీకు దగ్గరగా ఉన్న బస్సులు ముందుగా చూపిస్తున్నాము",
      loc_gps_fail: "GPS అందుబాటులో లేదు — ఎంచుకున్న నగరాన్ని చూపిస్తున్నాము",
      map_title: "లైవ్ బస్సు ట్రాకింగ్ మ్యాప్",
      map_sub: "ట్రాక్ చేయడానికి మ్యాప్ లేదా జాబితాలోని బస్సును నొక్కండి",
      buses_title: "సమీప బస్సులు & రద్దీ వివరాలు",
      buses_sub: "లైవ్ ETA, సీట్ల లభ్యత & మిస్ అయిన బస్సు సహాయం",
      voice_title: "వాయిస్ AI సహాయకుడు",
      voice_sub: 'ఇలా అడగండి: "నా బస్సు ఎక్కడ ఉంది?"',
      mic_idle: "తెలుగు లేదా ఏ భాషలోనైనా మాట్లాడటానికి నొక్కండి",
      mic_listening: "వింటున్నాను... ఇప్పుడు మాట్లాడండి",
      mic_unsupported: "ఈ బ్రౌజర్‌లో వాయిస్ ఇన్‌పుట్ సపోర్ట్ లేదు — క్రింద టైప్ చేయండి",
      send_btn: "పంపు",
      alerts_title: "ప్రోయాక్టివ్ AI అలర్ట్‌లు",
      alerts_sub: "ఆలస్యాలు, రాక సమయం & రూట్ మార్పులపై నిరంతర పర్యవేక్షణ",
      sim_label: "లైవ్ అలర్ట్‌లను పరీక్షించండి:",
      sim_delay: "+ ఆలస్యం",
      sim_divert: "రూట్ మార్పు",
      sim_rush: "అధిక రద్దీ",
      sim_reset: "రీసెట్",
      rush_low: "తక్కువ రద్దీ",
      rush_mod: "మధ్యస్థ రద్దీ",
      rush_high: "అధిక రద్దీ",
      missed_btn: "బస్సు మిస్ అయ్యాను",
      track_btn: "ట్రాక్ చేయండి",
      tracking_btn: "ట్రాకింగ్‌లో ఉంది",
      stop_track: "ఆపండి",
      map_fallback_note: "ఇంటరాక్టివ్ AP రూట్ ఫీడ్",
      welcome: "నమస్కారం! నేను మీ బహుభాషా APSRTC వాయిస్ AI సహాయకుడిని. 'నా బస్సు ఎక్కడ ఉంది?', 'రద్దీ ఎంత?', లేదా 'నా బస్సు మిస్ అయ్యాను' అని అడగండి.",
      chat_placeholder: "అడగండి: నా బస్సు ఎక్కడ ఉంది?",
      quick_chips: [
        "నా బస్సు ఎక్కడ ఉంది?",
        "బస్సులో రద్దీ ఎంత?",
        "నా బస్సు మిస్ అయ్యాను",
        "ఏమైనా ఆలస్యం ఉందా?",
        "APSRTC హెల్ప్‌లైన్ నంబర్",
      ],
    },
    hi: {
      brand_tagline: "स्मार्ट यात्रा • सुरक्षित यात्रा • आसान यात्रा",
      tab_dashboard: "लाइव डैशबोर्ड",
      tab_services: "सेवाएँ और हेल्पलाइन",
      tab_impact: "प्रभाव और योजना",
      use_gps: "मेरा GPS उपयोग करें",
      loc_default: "लाइव APSRTC रूट और बसें दिखाई जा रही हैं",
      loc_gps_ok: "GPS सक्रिय — बसें आपकी दूरी के अनुसार क्रमबद्ध",
      loc_gps_fail: "GPS उपलब्ध नहीं — चुना हुआ शहर दिख रहा है",
      map_title: "लाइव बस ट्रैकिंग मैप",
      map_sub: "ट्रैक करने के लिए किसी भी बस पर टैप करें",
      buses_title: "नज़दीकी बसें और भीड़ की स्थिति",
      buses_sub: "लाइव ETA, सीटों की उपलब्धता और छूटी बस की मदद",
      voice_title: "वॉइस AI सहायक",
      voice_sub: 'बोलें या लिखें: "मेरी बस कहाँ है?"',
      mic_idle: "हिन्दी या अपनी भाषा में बोलने के लिए टैप करें",
      mic_listening: "सुन रहा हूँ... अब बोलें",
      mic_unsupported: "इस ब्राउज़र में वॉइस इनपुट उपलब्ध नहीं है — नीचे टाइप करें",
      send_btn: "भेजें",
      alerts_title: "प्रोएक्टिव AI अलर्ट",
      alerts_sub: "देरी, आगमन और रूट बदलाव की निरंतर निगरानी",
      sim_label: "लाइव अलर्ट टेस्ट करें:",
      sim_delay: "+ देरी",
      sim_divert: "रूट बदलाव",
      sim_rush: "अधिक भीड़",
      sim_reset: "रीसेट",
      rush_low: "कम भीड़",
      rush_mod: "मध्यम",
      rush_high: "अधिक भीड़",
      missed_btn: "बस छूट गई",
      track_btn: "ट्रैक करें",
      tracking_btn: "ट्रैकिंग चालू",
      stop_track: "रोकें",
      map_fallback_note: "इंटरएक्टिव AP रूट फ़ीड",
      welcome: "नमस्कार! मैं आपका बहुभाषी APSRTC वॉइस AI सहायक हूँ। पूछें: 'मेरी बस कहाँ है?', 'भीड़ कैसी है?' या 'मेरी बस छूट गई'।",
      chat_placeholder: "पूछें: मेरी बस कहाँ है?",
      quick_chips: [
        "मेरी बस कहाँ है?",
        "भीड़ कैसी है?",
        "मेरी बस छूट गई",
        "क्या कोई देरी है?",
        "APSRTC हेल्पलाइन नंबर",
      ],
    },
    ta: {
      brand_tagline: "புத்திசாலி பயணம் • பாதுகாப்பான பயணம் • எளிதான பயணம்",
      tab_dashboard: "நேரலை டாஷ்போர்டு",
      tab_services: "சேவைகள் & உதவி எண்",
      tab_impact: "தாக்கம் & திட்டம்",
      use_gps: "என் GPS பயன்படுத்து",
      loc_default: "நேரலை APSRTC வழித்தடங்கள் & பேருந்துகள்",
      loc_gps_ok: "GPS இயக்கத்தில் — தூரத்தின்படி வரிசைப்படுத்தப்பட்டது",
      loc_gps_fail: "GPS கிடைக்கவில்லை — தேர்ந்தெடுத்த நகரம்",
      map_title: "நேரலை பேருந்து வரைபடம்",
      map_sub: "கண்காணிக்க பேருந்தைத் தட்டவும்",
      buses_title: "அருகிலுள்ள பேருந்துகள் & கூட்டம்",
      buses_sub: "நேரலை ETA, இருக்கைகள் & தவறிய பேருந்து உதவி",
      voice_title: "குரல் AI உதவியாளர்",
      voice_sub: 'கேளுங்கள்: "என் பேருந்து எங்கே?"',
      mic_idle: "தமிழில் பேச தட்டவும்",
      mic_listening: "கேட்கிறேன்... இப்போது பேசுங்கள்",
      mic_unsupported: "குரல் உள்ளீடு ஆதரிக்கப்படவில்லை — கீழே தட்டச்சு செய்யவும்",
      send_btn: "அனுப்பு",
      alerts_title: "முன்கூட்டிய AI எச்சரிக்கைகள்",
      alerts_sub: "தாமதம், வருகை மற்றும் வழி மாற்றக் கண்காணிப்பு",
      sim_label: "எச்சரிக்கைகளைச் சோதிக்க:",
      sim_delay: "+ தாமதம்",
      sim_divert: "வழி மாற்றம்",
      sim_rush: "அதிக கூட்டம்",
      sim_reset: "மீட்டமை",
      rush_low: "குறைந்த கூட்டம்",
      rush_mod: "மிதமானது",
      rush_high: "அதிக கூட்டம்",
      missed_btn: "தவறிவிட்டேன்",
      track_btn: "கண்காணி",
      tracking_btn: "கண்காணிக்கிறது",
      stop_track: "நிறுத்து",
      map_fallback_note: "AP வழித்தட நேரலை",
      welcome: "வணக்கம்! நான் உங்கள் APSRTC குரல் AI உதவியாளர். 'என் பேருந்து எங்கே?', 'கூட்டம் எப்படி?' அல்லது 'பேருந்து தவறிவிட்டது' என்று கேளுங்கள்.",
      chat_placeholder: "கேளுங்கள்: என் பேருந்து எங்கே?",
      quick_chips: [
        "என் பேருந்து எங்கே?",
        "கூட்டம் எப்படி உள்ளது?",
        "என் பேருந்து தவறிவிட்டது",
        "தாமதம் ஏதேனும் உள்ளதா?",
        "APSRTC உதவி எண்",
      ],
    },
    kn: {
      brand_tagline: "ಸ್ಮಾರ್ಟ್ ಪ್ರಯಾಣ • ಸುರಕ್ಷಿತ ಪ್ರಯಾಣ • ಸುಲಭ ಪ್ರಯಾಣ",
      tab_dashboard: "ಲೈವ್ ಡ್ಯಾಶ್‌ಬೋರ್ಡ್",
      tab_services: "ಸೇವೆಗಳು & ಸಹಾಯವಾಣಿ",
      tab_impact: "ಪ್ರಭಾವ & ಯೋಜನೆ",
      use_gps: "ನನ್ನ GPS ಬಳಸಿ",
      loc_default: "ಲೈವ್ APSRTC ಮಾರ್ಗಗಳು ಮತ್ತು ಬಸ್ಸುಗಳು",
      loc_gps_ok: "GPS ಸಕ್ರಿಯ — ನಿಮ್ಮ ದೂರದ ಪ್ರಕಾರ ವಿಂಗಡಿಸಲಾಗಿದೆ",
      loc_gps_fail: "GPS ಲಭ್ಯವಿಲ್ಲ — ಆಯ್ಕೆಮಾಡಿದ ನಗರ",
      map_title: "ಲೈವ್ ಬಸ್ ಟ್ರ್ಯಾಕಿಂಗ್ ನಕ್ಷೆ",
      map_sub: "ಟ್ರ್ಯಾಕ್ ಮಾಡಲು ಯಾವುದೇ ಬಸ್ ಟ್ಯಾಪ್ ಮಾಡಿ",
      buses_title: "ಹತ್ತಿರದ ಬಸ್ಸುಗಳು & ದಟ್ಟಣೆ",
      buses_sub: "ಲೈವ್ ETA, ಆಸನಗಳು & ತಪ್ಪಿದ ಬಸ್ ಸಹಾಯ",
      voice_title: "ಧ್ವನಿ AI ಸಹಾಯಕ",
      voice_sub: 'ಕೇಳಿ: "ನನ್ನ ಬಸ್ ಎಲ್ಲಿದೆ?"',
      mic_idle: "ಕನ್ನಡದಲ್ಲಿ ಮಾತನಾಡಲು ಟ್ಯಾಪ್ ಮಾಡಿ",
      mic_listening: "ಕೇಳುತ್ತಿದ್ದೇನೆ... ಈಗ ಮಾತನಾಡಿ",
      mic_unsupported: "ಧ್ವನಿ ಇನ್‌ಪುಟ್ ಲಭ್ಯವಿಲ್ಲ — ಕೆಳಗೆ ಟೈಪ್ ಮಾಡಿ",
      send_btn: "ಕಳುಹಿಸಿ",
      alerts_title: "ಮುನ್ಸೂಚಕ AI ಎಚ್ಚರಿಕೆಗಳು",
      alerts_sub: "ವಿಳಂಬ, ಆಗಮನ & ಮಾರ್ಗ ಬದಲಾವಣೆಯ ನಿರಂತರ ನಿಗಾ",
      sim_label: "ಲೈವ್ ಎಚ್ಚರಿಕೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ:",
      sim_delay: "+ ವಿಳಂಬ",
      sim_divert: "ಮಾರ್ಗ ಬದಲಾವಣೆ",
      sim_rush: "ಹೆಚ್ಚಿನ ದಟ್ಟಣೆ",
      sim_reset: "ರೀಸೆಟ್",
      rush_low: "ಕಡಿಮೆ ದಟ್ಟಣೆ",
      rush_mod: "ಮಧ್ಯಮ",
      rush_high: "ಹೆಚ್ಚಿನ ದಟ್ಟಣೆ",
      missed_btn: "ಬಸ್ ತಪ್ಪಿತು",
      track_btn: "ಟ್ರ್ಯಾಕ್ ಮಾಡಿ",
      tracking_btn: "ಟ್ರ್ಯಾಕ್ ಆಗುತ್ತಿದೆ",
      stop_track: "ನಿಲ್ಲಿಸಿ",
      map_fallback_note: "ಇಂಟರಾಕ್ಟಿವ್ AP ಮಾರ್ಗ ಫೀಡ್",
      welcome: "ನಮಸ್ಕಾರ! ನಾನು ನಿಮ್ಮ APSRTC ಧ್ವನಿ AI ಸಹಾಯಕ. 'ನನ್ನ ಬಸ್ ಎಲ್ಲಿದೆ?', 'ದಟ್ಟಣೆ ಹೇಗಿದೆ?' ಅಥವಾ 'ಬಸ್ ತಪ್ಪಿತು' ಎಂದು ಕೇಳಿ.",
      chat_placeholder: "ಕೇಳಿ: ನನ್ನ ಬಸ್ ಎಲ್ಲಿದೆ?",
      quick_chips: [
        "ನನ್ನ ಬಸ್ ಎಲ್ಲಿದೆ?",
        "ದಟ್ಟಣೆ ಹೇಗಿದೆ?",
        "ನನ್ನ ಬಸ್ ತಪ್ಪಿತು",
        "ಯಾವುದಾದರೂ ವಿಳಂಬವಿದೆಯೇ?",
        "APSRTC ಸಹಾಯವಾಣಿ ಸಂಖ್ಯೆ",
      ],
    },
    ml: {
      brand_tagline: "സ്മാർട്ട് യാത്ര • സുരക്ഷിത യാത്ര • എളുപ്പമുള്ള യാത്ര",
      tab_dashboard: "ലൈവ് ഡാഷ്ബോർഡ്",
      tab_services: "സേവനങ്ങളും ഹെൽപ്പ്‌ലൈനും",
      tab_impact: "സ്വാധീനവും പദ്ധതിയും",
      use_gps: "എന്റെ GPS ഉപയോഗിക്കുക",
      loc_default: "ലൈവ് APSRTC റൂട്ടുകളും ബസുകളും",
      loc_gps_ok: "GPS സജീവമാണ് — ദൂരമനുസരിച്ച് ക്രമീകരിച്ചു",
      loc_gps_fail: "GPS ലഭ്യമല്ല — തിരഞ്ഞെടുത്ത നഗരം",
      map_title: "ലൈവ് ബസ് ട്രാക്കിംഗ് മാപ്പ്",
      map_sub: "ട്രാക്ക് ചെയ്യാൻ ഏതെങ്കിലും ബസിൽ ടാപ്പ് ചെയ്യുക",
      buses_title: "അടുത്തുള്ള ബസുകളും തിരക്കും",
      buses_sub: "ലൈവ് ETA, സീറ്റുകൾ & നഷ്ടപ്പെട്ട ബസ് സഹായം",
      voice_title: "വോയിസ് AI സഹായി",
      voice_sub: 'ചോദിക്കുക: "എന്റെ ബസ് എവിടെയാണ്?"',
      mic_idle: "മലയാളത്തിൽ സംസാരിക്കാൻ ടാപ്പ് ചെയ്യുക",
      mic_listening: "കേൾക്കുന്നു... ഇപ്പോൾ സംസാരിക്കുക",
      mic_unsupported: "വോയിസ് ഇൻപുട്ട് ലഭ്യമല്ല — താഴെ ടൈപ്പ് ചെയ്യുക",
      send_btn: "അയയ്ക്കുക",
      alerts_title: "പ്രോആക്ടീവ് AI അലർട്ടുകൾ",
      alerts_sub: "വൈകൽ, വരവ് & റൂട്ട് മാറ്റം എന്നിവയുടെ നിരന്തര നിരീക്ഷണം",
      sim_label: "അലർട്ടുകൾ പരീക്ഷിക്കുക:",
      sim_delay: "+ വൈകൽ",
      sim_divert: "റൂട്ട് മാറ്റം",
      sim_rush: "കൂടിയ തിരക്ക്",
      sim_reset: "റീസെറ്റ്",
      rush_low: "കുറഞ്ഞ തിരക്ക്",
      rush_mod: "മിതമായത്",
      rush_high: "കൂടിയ തിരക്ക്",
      missed_btn: "ബസ് നഷ്ടപ്പെട്ടു",
      track_btn: "ട്രാക്ക് ചെയ്യുക",
      tracking_btn: "ട്രാക്കിംഗ് തുടരുന്നു",
      stop_track: "നിർത്തുക",
      map_fallback_note: "ഇന്ററാക്ടീവ് AP റൂട്ട് ഫീഡ്",
      welcome: "നമസ്കാരം! ഞാൻ നിങ്ങളുടെ APSRTC വോയിസ് AI സഹായിയാണ്. 'എന്റെ ബസ് എവിടെയാണ്?', 'തിരക്ക് എങ്ങനെയുണ്ട്?' അല്ലെങ്കിൽ 'ബസ് നഷ്ടപ്പെട്ടു' എന്ന് ചോദിക്കുക.",
      chat_placeholder: "ചോദിക്കുക: എന്റെ ബസ് എവിടെയാണ്?",
      quick_chips: [
        "എന്റെ ബസ് എവിടെയാണ്?",
        "തിരക്ക് എങ്ങനെയുണ്ട്?",
        "എന്റെ ബസ് നഷ്ടപ്പെട്ടു",
        "വൈകലുണ്ടോ?",
        "APSRTC ഹെൽപ്പ്‌ലൈൻ നമ്പർ",
      ],
    },
  };

  const state = {
    lang: "en",
    city: "all",
    rushFilter: "all",
    searchQuery: "",
    userLat: null,
    userLng: null,
    trackedBusId: null,
    voiceEnabled: true,
    lastSeenAlertId: null,
    data: null,
    recognition: null,
    listening: false,
    leafletMap: null,
    useLeaflet: false,
    didInitialFit: false,
    leafletLayers: {
      routes: [],
      stops: [],
      buses: {},
      userMarker: null,
    },
  };

  const el = (id) => document.getElementById(id);

  function escapeHtml(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function t(key) {
    return (I18N[state.lang] && I18N[state.lang][key]) || I18N.en[key] || key;
  }

  function speakText(text, lang = state.lang) {
    if (!state.voiceEnabled || !("speechSynthesis" in window) || !text) return;
    try {
      window.speechSynthesis.cancel();
      const utter = new SpeechSynthesisUtterance(text);
      utter.lang = (LANG_META[lang] || LANG_META.en).bcp47;
      utter.rate = 0.98;
      window.speechSynthesis.speak(utter);
    } catch (_) {
      // ignore synthesis errors
    }
  }

  function applyLanguage() {
    const meta = LANG_META[state.lang] || LANG_META.en;
    el("brandTagline").textContent = t("brand_tagline");
    if (el("langSelect")) el("langSelect").value = state.lang;
    el("speechLangPill").textContent = meta.pill;
    el("chatInput").placeholder = t("chat_placeholder");
    el("micStatus").textContent = state.listening ? t("mic_listening") : t("mic_idle");

    document.querySelectorAll("[data-i18n]").forEach((node) => {
      const key = node.getAttribute("data-i18n");
      if (I18N[state.lang] && I18N[state.lang][key]) {
        node.textContent = I18N[state.lang][key];
      }
    });

    renderQuickChips();
    if (state.data) {
      renderBuses();
      renderAlerts();
      renderTrackedBanner();
      renderMap();
    }
  }

  function renderQuickChips() {
    const container = el("quickChips");
    const chips = t("quick_chips");
    container.innerHTML = chips
      .map((q) => `<button type="button" class="chip-btn" data-query="${escapeHtml(q)}">${escapeHtml(q)}</button>`)
      .join("");
  }

  function appendChat(role, text, meta = "") {
    const log = el("chatLog");
    const div = document.createElement("div");
    div.className = `chat-msg ${role}`;
    div.innerHTML = `${escapeHtml(text)}${meta ? `<span class="chat-meta">${escapeHtml(meta)}</span>` : ""}`;
    log.appendChild(div);
    log.scrollTop = log.scrollHeight;
  }

  async function fetchHealth() {
    try {
      const res = await fetch("/api/health");
      const data = await res.json();
      el("aiModeText").textContent = data.gemini_configured ? "Gemini AI" : "Built-in AI";
      el("aiModeBadge").title = data.ai_mode;
    } catch (_) {
      el("aiModeText").textContent = "Offline";
    }
  }

  function initMap() {
    if (typeof window.L !== "undefined") {
      try {
        state.leafletMap = L.map("leafletMap", { zoomControl: true }).setView([15.9, 80.6], 7);
        L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
          attribution: "&copy; OpenStreetMap",
          maxZoom: 18,
        }).addTo(state.leafletMap);
        state.useLeaflet = true;
        el("leafletMap").classList.remove("hidden");
        el("svgMapFallback").classList.add("hidden");
        return;
      } catch (_) {
        state.useLeaflet = false;
      }
    }
    el("leafletMap").classList.add("hidden");
    el("svgMapFallback").classList.remove("hidden");
  }

  function fitMapToData() {
    if (!state.useLeaflet || !state.data) return;
    const pts = [];
    (state.data.stops || []).forEach((s) => pts.push([s.lat, s.lng]));
    (state.data.buses || []).forEach((b) => pts.push([b.lat, b.lng]));
    if (pts.length >= 2) {
      state.leafletMap.fitBounds(pts, { padding: [28, 28], maxZoom: 13 });
    } else if (pts.length === 1) {
      state.leafletMap.setView(pts[0], 13);
    }
  }

  function renderLeafletMap(data) {
    const map = state.leafletMap;
    if (!map) return;

    // Clear old route polylines and stop markers
    state.leafletLayers.routes.forEach((l) => map.removeLayer(l));
    state.leafletLayers.stops.forEach((l) => map.removeLayer(l));
    state.leafletLayers.routes = [];
    state.leafletLayers.stops = [];

    const stopMap = new Map(data.stops.map((s) => [s.id, s]));

    data.routes.forEach((route) => {
      const coords = route.stops
        .map((id) => stopMap.get(id))
        .filter(Boolean)
        .map((s) => [s.lat, s.lng]);
      if (coords.length >= 2) {
        const line = L.polyline(coords, {
          color: route.color || "#0B5ED7",
          weight: 4,
          opacity: 0.72,
        }).addTo(map);
        state.leafletLayers.routes.push(line);
      }
    });

    data.stops.forEach((s) => {
      const label = state.lang === "te" ? s.name_te : s.name;
      const m = L.circleMarker([s.lat, s.lng], {
        radius: 5,
        color: "#0B3A6E",
        weight: 2,
        fillColor: "#FFFFFF",
        fillOpacity: 1,
      })
        .bindTooltip(label, { direction: "top" })
        .addTo(map);
      state.leafletLayers.stops.push(m);
    });

    // Update or create bus markers
    const activeIds = new Set(data.buses.map((b) => b.id));
    Object.keys(state.leafletLayers.buses).forEach((id) => {
      if (!activeIds.has(id)) {
        map.removeLayer(state.leafletLayers.buses[id]);
        delete state.leafletLayers.buses[id];
      }
    });

    data.buses.forEach((b) => {
      const tracked = b.id === state.trackedBusId;
      const icon = L.divIcon({
        className: "",
        html: `<div class="bus-pin rush-${b.rush} ${tracked ? "tracked" : ""}">🚌 ${escapeHtml(b.route_code)}</div>`,
        iconSize: [58, 24],
        iconAnchor: [29, 12],
      });
      const label = state.lang === "te" ? b.route_name_te : b.route_name;
      const nextName = state.lang === "te" ? b.next_stop_name_te : b.next_stop_name;
      const rushLbl = state.lang === "te" ? b.rush_label_te : b.rush_label;
      const popup = `<strong>${escapeHtml(b.route_code)} — ${escapeHtml(label)}</strong><br/>ETA: ${b.eta_min} min • ${escapeHtml(rushLbl)}<br/>Next: ${escapeHtml(nextName)}`;

      if (state.leafletLayers.buses[b.id]) {
        state.leafletLayers.buses[b.id].setLatLng([b.lat, b.lng]).setIcon(icon).setPopupContent(popup);
      } else {
        const marker = L.marker([b.lat, b.lng], { icon })
          .bindPopup(popup)
          .on("click", () => selectTrackedBus(b.id, true))
          .addTo(map);
        state.leafletLayers.buses[b.id] = marker;
      }
    });

    if (state.userLat !== null && state.userLng !== null) {
      if (state.leafletLayers.userMarker) {
        state.leafletLayers.userMarker.setLatLng([state.userLat, state.userLng]);
      } else {
        state.leafletLayers.userMarker = L.circleMarker([state.userLat, state.userLng], {
          radius: 8,
          color: "#fff",
          weight: 2,
          fillColor: "#0B5ED7",
          fillOpacity: 1,
        })
          .bindTooltip("You")
          .addTo(map);
      }
    }
  }

  function renderSvgFallbackMap(data) {
    const container = el("svgMapFallback");
    const stops = data.stops || [];
    const buses = data.buses || [];
    if (!stops.length && !buses.length) {
      container.innerHTML = "";
      return;
    }

    const pts = [
      ...stops.map((s) => ({ lat: s.lat, lng: s.lng })),
      ...buses.map((b) => ({ lat: b.lat, lng: b.lng })),
    ];
    let minLat = Math.min(...pts.map((p) => p.lat));
    let maxLat = Math.max(...pts.map((p) => p.lat));
    let minLng = Math.min(...pts.map((p) => p.lng));
    let maxLng = Math.max(...pts.map((p) => p.lng));
    const padLat = Math.max((maxLat - minLat) * 0.16, 0.01);
    const padLng = Math.max((maxLng - minLng) * 0.16, 0.01);
    minLat -= padLat;
    maxLat += padLat;
    minLng -= padLng;
    maxLng += padLng;

    const W = 720;
    const H = 340;
    const toXY = (lat, lng) => {
      const x = ((lng - minLng) / (maxLng - minLng)) * (W - 60) + 30;
      const y = H - (((lat - minLat) / (maxLat - minLat)) * (H - 50) + 25);
      return [x, y];
    };

    const stopMap = new Map(stops.map((s) => [s.id, s]));
    const routeSvg = data.routes
      .map((r) => {
        const d = r.stops
          .map((id) => stopMap.get(id))
          .filter(Boolean)
          .map((s, i) => {
            const [x, y] = toXY(s.lat, s.lng);
            return `${i === 0 ? "M" : "L"}${x.toFixed(1)},${y.toFixed(1)}`;
          })
          .join(" ");
        return `<path d="${d}" fill="none" stroke="${r.color}" stroke-width="4" stroke-linecap="round" opacity="0.75"/>`;
      })
      .join("");

    const stopsSvg = stops
      .map((s) => {
        const [x, y] = toXY(s.lat, s.lng);
        const name = state.lang === "te" ? s.name_te : s.name;
        const shortName = name.length > 20 ? name.slice(0, 18) + "…" : name;
        return `
          <g>
            <circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="5" fill="#fff" stroke="#0B3A6E" stroke-width="2"/>
            <text x="${(x + 8).toFixed(1)}" y="${(y + 4).toFixed(1)}" font-size="11" fill="#10243A" font-weight="600">${escapeHtml(shortName)}</text>
          </g>`;
      })
      .join("");

    const rushColors = { low: "#0F9D58", moderate: "#E67E22", high: "#D93025" };
    const busesSvg = buses
      .map((b) => {
        const [x, y] = toXY(b.lat, b.lng);
        const tracked = b.id === state.trackedBusId;
        const fill = rushColors[b.rush] || "#0B3A6E";
        return `
          <g class="svg-bus" data-bus-id="${escapeHtml(b.id)}" style="cursor:pointer;">
            ${tracked ? `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="18" fill="#F4C430" opacity="0.45"/>` : ""}
            <rect x="${(x - 24).toFixed(1)}" y="${(y - 12).toFixed(1)}" width="48" height="24" rx="12" fill="${fill}" stroke="#fff" stroke-width="2"/>
            <text x="${x.toFixed(1)}" y="${(y + 4).toFixed(1)}" text-anchor="middle" font-size="11" fill="#fff" font-weight="800">${escapeHtml(b.route_code)}</text>
          </g>`;
      })
      .join("");

    container.innerHTML = `<svg viewBox="0 0 ${W} ${H}" width="100%" height="100%" preserveAspectRatio="xMidYMid meet">${routeSvg}${stopsSvg}${busesSvg}</svg>`;
    container.querySelectorAll(".svg-bus").forEach((node) => {
      node.addEventListener("click", () => {
        selectTrackedBus(node.getAttribute("data-bus-id"), true);
      });
    });
  }

  function renderMap() {
    if (!state.data) return;
    if (state.useLeaflet) {
      renderLeafletMap(state.data);
    } else {
      renderSvgFallbackMap(state.data);
    }
  }

  function focusCityOnMap() {
    if (!state.useLeaflet || !state.data) return;
    if (state.city === "all") {
      fitMapToData();
      return;
    }
    const cityObj = state.data.cities.find((c) => c.id === state.city);
    if (cityObj) {
      state.leafletMap.setView(cityObj.center, cityObj.zoom);
    } else {
      fitMapToData();
    }
  }

  function renderTrackedBanner() {
    const banner = el("trackedBanner");
    if (!state.trackedBusId || !state.data) {
      banner.classList.add("hidden");
      return;
    }
    const bus = state.data.buses.find((b) => b.id === state.trackedBusId);
    if (!bus) {
      banner.classList.add("hidden");
      return;
    }
    banner.classList.remove("hidden");
    const routeName = state.lang === "te" ? bus.route_name_te : bus.route_name;
    const nextName = state.lang === "te" ? bus.next_stop_name_te : bus.next_stop_name;
    const rushLbl = state.lang === "te" ? bus.rush_label_te : bus.rush_label;
    const eta = bus.distance_km !== null ? bus.eta_user_min : bus.eta_min;

    el("trackedTitle").textContent =
      state.lang === "te"
        ? `ట్రాకింగ్: రూట్ ${bus.route_code} (${bus.id})`
        : `Tracking: Route ${bus.route_code} (${bus.id})`;
    el("trackedSubtitle").textContent =
      state.lang === "te"
        ? `${routeName} • ${nextName} వద్ద ${eta} నిమి. • ${rushLbl}`
        : `${routeName} • ETA ${eta} min to ${nextName} • ${rushLbl}`;
  }

  function renderBuses() {
    const list = el("busList");
    const rawBuses = state.data ? state.data.buses : [];
    const q = state.searchQuery.trim().toLowerCase();
    const buses = rawBuses.filter((b) => {
      if (state.rushFilter !== "all" && b.rush !== state.rushFilter) return false;
      if (!q) return true;
      return (
        b.route_code.toLowerCase().includes(q) ||
        b.route_name.toLowerCase().includes(q) ||
        b.route_name_te.includes(q) ||
        b.id.toLowerCase().includes(q) ||
        b.city.toLowerCase().includes(q) ||
        b.next_stop_name.toLowerCase().includes(q) ||
        b.next_stop_name_te.includes(q)
      );
    });
    el("busCountBadge").textContent = `${buses.length} / ${state.data?.total_fleet || rawBuses.length} ${state.lang === "te" ? "బస్సులు" : "buses"}`;

    if (!buses.length) {
      list.innerHTML = `<p class="status-text" style="padding:12px;">${state.lang === "te" ? "మీ సెర్చ్‌కు సరిపోలే బస్సులు లేవు." : "No buses match your search or rush filter."}</p>`;
      return;
    }

    list.innerHTML = buses
      .map((b) => {
        const tracked = b.id === state.trackedBusId;
        const routeName = state.lang === "te" ? b.route_name_te : b.route_name;
        const nextStop = state.lang === "te" ? b.next_stop_name_te : b.next_stop_name;
        const rushLabel = state.lang === "te" ? b.rush_label_te : b.rush_label;
        const rushDesc = state.lang === "te" ? b.rush_desc_te : b.rush_desc;
        const eta = b.distance_km !== null ? b.eta_user_min : b.eta_min;
        const distTxt = b.distance_km !== null ? ` • ${b.distance_km} km` : "";
        const delayTxt =
          b.delay_min > 0
            ? `<span class="delay-badge">+${b.delay_min} ${state.lang === "te" ? "నిమి. ఆలస్యం" : "min delay"}</span>`
            : "";
        const divertTxt = b.diverted
          ? `<span class="divert-badge">${state.lang === "te" ? "రూట్ మార్పు" : "Diverted"}</span>`
          : "";

        return `
          <article class="bus-card ${tracked ? "tracked" : ""}">
            <div class="bus-top">
              <div class="bus-route-wrap">
                <span class="route-badge" style="background:${escapeHtml(b.color)}">${escapeHtml(b.route_code)}</span>
                <div>
                  <h3 class="bus-title">${escapeHtml(routeName)}</h3>
                  <p class="bus-meta">${escapeHtml(b.id)} • ${escapeHtml(b.route_type)}${escapeHtml(distTxt)}</p>
                </div>
              </div>
              <div class="bus-eta">
                <div class="eta-big">${eta} ${state.lang === "te" ? "నిమి." : "min"}</div>
                <div class="eta-sub">${state.lang === "te" ? "రాక సమయం" : "ETA"}</div>
              </div>
            </div>

            <div class="bus-badges">
              <span class="rush-badge ${escapeHtml(b.rush)}">${escapeHtml(rushLabel)} • ${escapeHtml(rushDesc)} (${b.seats_available} ${state.lang === "te" ? "సీట్లు" : "seats"})</span>
              ${delayTxt}
              ${divertTxt}
            </div>

            <div class="progress-bar" aria-label="Route progress ${b.progress_pct}%">
              <div class="progress-fill" style="width:${b.progress_pct}%"></div>
            </div>

            <div class="bus-footer">
              <span class="next-stop-txt">${state.lang === "te" ? "తదుపరి స్టాప్:" : "Next stop:"} <strong>${escapeHtml(nextStop)}</strong></span>
              <div class="bus-actions">
                <button type="button" class="btn btn-missed" data-missed-id="${escapeHtml(b.id)}">${escapeHtml(t("missed_btn"))}</button>
                <button type="button" class="btn btn-track ${tracked ? "active" : ""}" data-track-id="${escapeHtml(b.id)}">
                  ${escapeHtml(tracked ? t("tracking_btn") : t("track_btn"))}
                </button>
              </div>
            </div>
          </article>
        `;
      })
      .join("");

    list.querySelectorAll("[data-track-id]").forEach((btn) => {
      btn.addEventListener("click", () => selectTrackedBus(btn.getAttribute("data-track-id"), true));
    });
    list.querySelectorAll("[data-missed-id]").forEach((btn) => {
      btn.addEventListener("click", () => handleMissedBus(btn.getAttribute("data-missed-id")));
    });
  }

  function renderAlerts() {
    const feed = el("alertsFeed");
    const alerts = state.data ? state.data.alerts : [];
    feed.innerHTML = alerts
      .map((a) => {
        const title = state.lang === "te" ? a.title_te : a.title_en;
        const msg = state.lang === "te" ? a.message_te : a.message_en;
        return `
          <div class="alert-item ${escapeHtml(a.kind)}">
            <div class="alert-head">
              <span>${escapeHtml(title)}</span>
              <span class="alert-time">${escapeHtml(a.timestamp)}</span>
            </div>
            <p class="alert-body">${escapeHtml(msg)}</p>
          </div>
        `;
      })
      .join("");
  }

  function selectTrackedBus(busId, announce = false) {
    state.trackedBusId = busId;
    renderTrackedBanner();
    renderBuses();
    renderMap();

    const bus = state.data?.buses.find((b) => b.id === busId);
    if (bus && state.useLeaflet) {
      state.leafletMap.panTo([bus.lat, bus.lng], { animate: true });
    }
    if (bus && announce) {
      const msg =
        state.lang === "te"
          ? `రూట్ ${bus.route_code} ట్రాకింగ్ ప్రారంభించబడింది. ${bus.next_stop_name_te} వద్ద ${bus.eta_min} నిమిషాల్లో వస్తుంది.`
          : `Now tracking Route ${bus.route_code}. Arriving at ${bus.next_stop_name} in ${bus.eta_min} minutes.`;
      speakText(msg, state.lang);
    }
  }

  async function fetchState() {
    const params = new URLSearchParams({ city: state.city });
    if (state.userLat !== null && state.userLng !== null) {
      params.set("lat", String(state.userLat));
      params.set("lng", String(state.userLng));
    }
    try {
      const res = await fetch(`/api/state?${params.toString()}`);
      const data = await res.json();
      state.data = data;
      el("lastUpdateText").textContent = data.timestamp;

      // Detect new proactive alert and speak it aloud
      if (data.alerts && data.alerts.length > 0) {
        const newest = data.alerts[0];
        if (state.lastSeenAlertId !== null && newest.id !== state.lastSeenAlertId) {
          speakText(state.lang === "te" ? newest.message_te : newest.message_en, state.lang);
        }
        state.lastSeenAlertId = newest.id;
      }

      renderMap();
      renderBuses();
      renderAlerts();
      renderTrackedBanner();
    } catch (_) {
      // Keep UI responsive during transient errors
    }
  }

  async function sendChat(text) {
    const clean = (text || "").trim();
    if (!clean) {
      el("chatInput").focus();
      return;
    }
    appendChat("user", clean);
    el("chatInput").value = "";

    const thinkingNode = document.createElement("div");
    thinkingNode.className = "chat-msg ai";
    thinkingNode.textContent = state.lang === "te" ? "ఆలోచిస్తున్నాను..." : "Checking live APSRTC fleet...";
    el("chatLog").appendChild(thinkingNode);
    el("chatLog").scrollTop = el("chatLog").scrollHeight;

    try {
      const res = await fetch("/api/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          message: clean,
          language: state.lang,
          city: state.city,
          lat: state.userLat,
          lng: state.userLng,
          trackedBusId: state.trackedBusId,
        }),
      });
      if (!res.ok) {
        throw new Error(`HTTP ${res.status}`);
      }
      const data = await res.json();
      thinkingNode.remove();
      const replyLang = data.language || state.lang;
      appendChat("ai", data.reply, `Agent • ${data.provider || "AI"}`);
      speakText(data.reply, replyLang);

      if (data.busId && (data.action === "track_bus" || data.action === "focus_bus")) {
        selectTrackedBus(data.busId, false);
      }
      fetchState();
    } catch (err) {
      thinkingNode.remove();
      const msg =
        state.lang === "te"
          ? `సర్వర్‌తో కనెక్ట్ కాలేకపోయాము (${err.message}).`
          : `Could not reach the AI assistant (${err.message}). Make sure server.py is running.`;
      appendChat("ai", msg, "Error");
    }
  }

  async function handleMissedBus(busId) {
    try {
      const res = await fetch("/api/missed", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ busId, city: state.city }),
      });
      const data = await res.json();
      const msg = state.lang === "te" ? data.message_te : data.message_en;
      appendChat("ai", msg, state.lang === "te" ? "మిస్ అయిన బస్సు సహాయం" : "Missed Bus Recovery");
      speakText(msg, state.lang);
      if (data.next_bus?.id) {
        selectTrackedBus(data.next_bus.id, false);
      }
      fetchState();
    } catch (_) {
      // ignore
    }
  }

  async function triggerSimEvent(event) {
    try {
      await fetch("/api/simulate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ event, busId: state.trackedBusId }),
      });
      await fetchState();
    } catch (_) {
      // ignore
    }
  }

  function startVoiceRecognition(overrideLang = null) {
    const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (!SpeechRec) {
      const msg = t("mic_unsupported");
      el("micStatus").textContent = msg;
      appendChat("ai", msg, "Voice Notice");
      return;
    }

    if (state.listening && state.recognition) {
      try { state.recognition.stop(); } catch (_) {}
      return;
    }

    const recLang = overrideLang || (LANG_META[state.lang] || LANG_META.en).bcp47;
    const rec = new SpeechRec();
    state.recognition = rec;
    rec.lang = recLang;
    rec.interimResults = false;
    rec.maxAlternatives = 1;

    rec.onstart = () => {
      state.listening = true;
      el("micBtn").classList.add("listening");
      el("micStatus").textContent = `${t("mic_listening")} (${recLang})`;
    };

    rec.onresult = (evt) => {
      const transcript = evt.results?.[0]?.[0]?.transcript || "";
      if (transcript) {
        el("micStatus").textContent = `"${transcript}"`;
        sendChat(transcript);
      }
    };

    rec.onerror = (evt) => {
      state.listening = false;
      el("micBtn").classList.remove("listening");
      const code = evt?.error || "unknown";
      if (code === "language-not-supported" && recLang !== "en-US") {
        el("micStatus").textContent = "Retrying voice input with English (en-US)...";
        setTimeout(() => startVoiceRecognition("en-US"), 150);
        return;
      }
      const errMap = {
        "not-allowed": "Microphone permission blocked. Allow mic access in your browser address bar, or type below.",
        "service-not-allowed": "Microphone service blocked by browser settings. Please type your question below.",
        "no-speech": "No speech heard — tap the mic and speak clearly, or type below.",
        "audio-capture": "No microphone detected on this device. Please type your question below.",
        "network": "Voice recognition needs internet in this browser. Type your question below — the AI chat still works offline!",
      };
      const friendly = errMap[code] || `Voice input error (${code}). You can type your question below.`;
      el("micStatus").textContent = friendly;
    };

    rec.onend = () => {
      state.listening = false;
      el("micBtn").classList.remove("listening");
    };

    try {
      rec.start();
    } catch (err) {
      state.listening = false;
      el("micBtn").classList.remove("listening");
      el("micStatus").textContent = `Could not start microphone (${err.message}). Try typing below.`;
    }
  }

  function bindEvents() {
    // Tabs
    document.querySelectorAll(".tab-btn").forEach((btn) => {
      btn.addEventListener("click", () => {
        const target = btn.getAttribute("data-tab");
        document.querySelectorAll(".tab-btn").forEach((b) => {
          b.classList.toggle("active", b === btn);
          b.setAttribute("aria-selected", String(b === btn));
        });
        el("panelDashboard").classList.toggle("active", target === "dashboard");
        if (el("panelServices")) el("panelServices").classList.toggle("active", target === "services");
        el("panelImpact").classList.toggle("active", target === "impact");
        if (target === "dashboard" && state.useLeaflet) {
          setTimeout(() => state.leafletMap.invalidateSize(), 120);
        }
      });
    });

    // Language selector (6 languages)
    const langSelect = el("langSelect");
    if (langSelect) {
      langSelect.addEventListener("change", (e) => {
        state.lang = e.target.value;
        applyLanguage();
        appendChat("ai", t("welcome"), `Language • ${(LANG_META[state.lang] || LANG_META.en).label}`);
      });
    }

    // Voice mute toggle
    el("voiceToggleBtn").addEventListener("click", () => {
      state.voiceEnabled = !state.voiceEnabled;
      el("voiceToggleBtn").classList.toggle("muted", !state.voiceEnabled);
      el("voiceToggleIcon").textContent = state.voiceEnabled ? "🔊" : "🔇";
      if (!state.voiceEnabled && "speechSynthesis" in window) {
        window.speechSynthesis.cancel();
      }
    });

    // City select
    el("citySelect").addEventListener("change", async (e) => {
      state.city = e.target.value;
      state.trackedBusId = null;
      await fetchState();
      focusCityOnMap();
    });

    // GPS
    el("gpsBtn").addEventListener("click", () => {
      if (!navigator.geolocation) {
        el("locationStatus").textContent = t("loc_gps_fail");
        return;
      }
      navigator.geolocation.getCurrentPosition(
        async (pos) => {
          state.userLat = pos.coords.latitude;
          state.userLng = pos.coords.longitude;
          state.city = "all";
          el("citySelect").value = "all";
          el("locationStatus").textContent = t("loc_gps_ok");
          await fetchState();
          if (state.useLeaflet) {
            state.leafletMap.setView([state.userLat, state.userLng], 12);
          }
        },
        () => {
          el("locationStatus").textContent = t("loc_gps_fail");
        },
        { timeout: 6000 }
      );
    });

    // Tracked banner buttons
    el("trackedMissedBtn").addEventListener("click", () => {
      if (state.trackedBusId) handleMissedBus(state.trackedBusId);
    });
    el("trackedClearBtn").addEventListener("click", () => {
      state.trackedBusId = null;
      renderTrackedBanner();
      renderBuses();
      renderMap();
    });

    // Fit map button
    const fitBtn = el("fitMapBtn");
    if (fitBtn) {
      fitBtn.addEventListener("click", fitMapToData);
    }

    // Search & Rush Filter
    const searchInput = el("busSearchInput");
    if (searchInput) {
      searchInput.addEventListener("input", (e) => {
        state.searchQuery = e.target.value || "";
        renderBuses();
      });
    }
    document.querySelectorAll(".rush-filters [data-rush]").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.rushFilter = btn.getAttribute("data-rush");
        document.querySelectorAll(".rush-filters [data-rush]").forEach((b) => {
          b.classList.toggle("active", b === btn);
        });
        renderBuses();
      });
    });

    // Mic & floating mic
    el("micBtn").addEventListener("click", () => startVoiceRecognition());
    el("fabMicBtn").addEventListener("click", () => {
      el("micBtn").scrollIntoView({ behavior: "smooth", block: "center" });
      startVoiceRecognition();
    });

    // Quick chips
    el("quickChips").addEventListener("click", (e) => {
      const btn = e.target.closest("[data-query]");
      if (btn) sendChat(btn.getAttribute("data-query"));
    });

    // Chat form
    el("chatForm").addEventListener("submit", (e) => {
      e.preventDefault();
      sendChat(el("chatInput").value);
    });

    // Agent event simulator
    document.querySelectorAll("[data-sim]").forEach((btn) => {
      btn.addEventListener("click", () => triggerSimEvent(btn.getAttribute("data-sim")));
    });

    // GTFS Connector Form
    const gtfsForm = el("gtfsForm");
    if (gtfsForm) {
      gtfsForm.addEventListener("submit", async (e) => {
        e.preventDefault();
        el("gtfsStatusText").textContent = "Syncing GTFS feed...";
        try {
          const res = await fetch("/api/gtfs/config", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
              gtfs_rt_url: el("gtfsRtUrl").value.trim(),
              gtfs_static_path: el("gtfsStaticPath").value.trim(),
              mode: "auto",
            }),
          });
          renderGtfsStatus(await res.json());
        } catch (err) {
          el("gtfsStatusText").textContent = `Sync error: ${err.message}`;
        }
      });
    }
    const gtfsResetBtn = el("gtfsResetBtn");
    if (gtfsResetBtn) {
      gtfsResetBtn.addEventListener("click", async () => {
        el("gtfsRtUrl").value = "";
        el("gtfsStaticPath").value = "";
        const res = await fetch("/api/gtfs/config", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ mode: "simulated" }),
        });
        renderGtfsStatus(await res.json());
      });
    }
  }

  function renderGtfsStatus(st) {
    if (!el("gtfsModeBadge")) return;
    const isLive = st.mode === "gtfs_rt_json";
    el("gtfsModeBadge").textContent = isLive
      ? `GTFS-RT Live (${st.live_vehicle_count} vehicles)`
      : "Simulated Fleet (28 buses)";
    const parts = [];
    parts.push(`Mode: ${isLive ? "GTFS-RT JSON Feed" : "Simulated live APSRTC fleet"}`);
    if (st.static_summary) {
      const s = st.static_summary;
      parts.push(`Static ZIP loaded — stops: ${s.stops ?? 0}, routes: ${s.routes ?? 0}, trips: ${s.trips ?? 0}`);
    }
    if (st.last_sync) parts.push(`Last sync: ${st.last_sync}`);
    if (st.last_error) parts.push(`Note: ${st.last_error}`);
    el("gtfsStatusText").textContent = parts.join(" • ");
  }

  async function fetchInfoAndGtfs() {
    try {
      const [infoRes, gtfsRes] = await Promise.all([fetch("/api/info"), fetch("/api/gtfs/status")]);
      const info = await infoRes.json();
      const gtfs = await gtfsRes.json();

      if (el("infoNoteText") && info.note) el("infoNoteText").textContent = info.note;

      if (el("servicesGrid")) {
        el("servicesGrid").innerHTML = (info.services || [])
          .map(
            (s) => `
            <article class="info-tile ${s.ac ? "tile-blue" : "tile-green"}">
              <span class="ac-badge ${s.ac ? "ac" : "non-ac"}">${s.ac ? "AC" : "Non-AC"} • ${escapeHtml(s.tier)}</span>
              <h3>${escapeHtml(s.name)}</h3>
              <p style="font-size:0.78rem; color:var(--navy); font-weight:600; margin-bottom:4px;">${escapeHtml(s.name_te)}</p>
              <p>${escapeHtml(s.best_for)}</p>
            </article>`
          )
          .join("");
      }

      if (el("helplinesList")) {
        el("helplinesList").innerHTML = (info.helplines || [])
          .map((h) => {
            const href = h.type === "phone" ? `tel:${h.value}` : `mailto:${h.value}`;
            return `<div class="link-row"><strong>${escapeHtml(h.label)}</strong><a href="${escapeHtml(href)}">${escapeHtml(h.value)}</a></div>`;
          })
          .join("");
      }

      if (el("portalsList")) {
        el("portalsList").innerHTML = (info.portals || [])
          .map(
            (p) => `
            <div class="link-row">
              <div><strong>${escapeHtml(p.name)}</strong><span class="link-desc">${escapeHtml(p.desc)}</span></div>
              <a href="${escapeHtml(p.url)}" target="_blank" rel="noopener">Open ↗</a>
            </div>`
          )
          .join("");
      }

      if (el("openDataList")) {
        el("openDataList").innerHTML = (info.open_data_feeds || [])
          .map(
            (f) => `
            <div class="link-row">
              <div><strong>${escapeHtml(f.name)}</strong><span class="link-desc">${escapeHtml(f.desc)}</span></div>
              <a href="${escapeHtml(f.url)}" target="_blank" rel="noopener">View ↗</a>
            </div>`
          )
          .join("");
      }

      renderGtfsStatus(gtfs);
    } catch (_) {
      // ignore
    }
  }

  async function init() {
    initMap();
    bindEvents();
    applyLanguage();
    appendChat("ai", t("welcome"), "APSRTC Agent");
    await fetchHealth();
    await fetchInfoAndGtfs();
    await fetchState();
    focusCityOnMap();
    setInterval(fetchState, 2500);
  }

  init();
})();
