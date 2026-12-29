# APSRTC Bus Assistance — Bilingual Voice AI & Live Tracking

*Travel Smart • Travel Safe • Travel Easily*

An AI-powered, mobile-first web application that helps Andhra Pradesh citizens track **APSRTC government buses** in real time using **Telugu and English voice interaction**.

## Features
- **Bilingual Voice AI (`EN` / `తెలుగు`)**: Speak queries like *"Where is my bus?"* or *"నా బస్సు ఎక్కడ ఉంది?"* using the Web Speech API, with spoken replies.
- **Live Bus Tracking Map**: Interactive Leaflet/OpenStreetMap view (with automatic SVG route-map fallback) showing moving buses across **Vijayawada**, **Visakhapatnam**, **Guntur**, and **Tirupati** (including rural/town feeders like Mangalagiri, Gannavaram, Bheemunipatnam, and Chandragiri).
- **Crowd / Rush Status**: Color-coded **Low Rush** (seats available), **Moderate** (limited seats), and **High Rush** (expect crowd) indicators with crowd-aware recommendations.
- **Missed Bus Recovery**: Tap **"I Missed It"** or tell the AI you missed your bus to immediately get the next available bus and ETA.
- **Proactive Agentic Alerts**: Background monitoring and interactive demo controls (**+ Delay**, **Route Change**, **High Rush**, **Reset**) that push voice + visual alerts.
- **Impact, Why It Matters & Plan**: Dedicated tab presenting beneficiaries, mission, Agentic AI workflow, tech stack, and roadmap.

## Tech Stack
- **Backend**: Pure Python standard library (`server.py`, `simulation.py`, `ai_agent.py`) — zero external dependencies required!
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **AI**: Google Gemini API (optional, via `.env`) with a built-in bilingual fallback agent
- **Voice**: Web Speech API (`en-IN` and `te-IN`)
- **Maps & GPS**: Leaflet + OpenStreetMap (with SVG fallback) & Browser Geolocation API

## Run Locally
```bash
python server.py
```
Then open `http://localhost:8000` in your browser.

## Optional: Enable Google Gemini API
1. Get a free API key from [Google AI Studio](https://aistudio.google.com/apikey).
2. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
3. Add your key:
   ```env
   GEMINI_API_KEY=your_key_here
   GEMINI_MODEL=gemini-3.8-flash
   ```
4. Restart `python server.py`. Never commit `.env` to GitHub (it is already in `.gitignore`).

## Project Structure
```
apsrtc-bus-assistance/
├── server.py         # Python HTTP server & REST APIs
├── simulation.py     # Live simulated APSRTC routes, buses & alerts
├── ai_agent.py       # Bilingual (TE/EN) Gemini + built-in fallback agent
├── static/
│   ├── index.html    # Mobile-first dashboard & Impact/Plan page
│   ├── styles.css    # Responsive APSRTC-themed UI styling
│   └── app.js        # Live map, Voice AI & proactive alerts logic
├── .env.example      # API key configuration template
├── .gitignore        # Protects .env and Python cache files
└── README.md
```
