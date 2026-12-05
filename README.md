# COVID-19 Historical Data Explorer (04-21-2020)

A lightweight **Python & Flask** web service and REST data lookup engine indexing an archived **April 21, 2020 global COVID-19 snapshot** across **248 countries and territories**. Designed with an O(1) in-memory country-code index and wired to route live browser searches through **Apigee-Style Enterprise API Gateway**.

**Live Web Application:** [https://covid-data-explorer.onrender.com](https://covid-data-explorer.onrender.com)

---

## Architecture & Request Flow

```text
[Browser Frontend (HTML / CSS / JS)]
                 │
                 ▼  (HTTPS + x-api-key)
[apigee-style-gateway (/v1/covid/:code)]
                 │
                 ▼  (GET /api/covid?q=...)
┌──────────────────────────────────────────────────────────┐
│               Python 3 / Flask + Gunicorn                │
│                                                          │
│  • Startup Indexing: Preloads coviddata.json into O(1)   │
│    ISO 2-letter CountryCode hash map                     │
│  • Dual Search Engine: Exact code lookup (US, IT, AF)    │
│    with partial country-name fallback matching           │
│  • Dual Output: Server-rendered HTML shell + /api/covid  │
│    JSON endpoint for API Gateway consumption             │
└──────────────────────────────────────────────────────────┘
```

## Key Technical Features
* **Sub-Millisecond $O(1)$ Lookups:** Pre-indexes all 248 country records in memory at Gunicorn startup for instant response times without database overhead.
* **Gateway-Routed Search Experience:** Intercepts user searches via client-side JavaScript (`fetch`) and routes queries through `apigee-style-gateway` with API key authentication and trace ID display.
* **Automated CI Pipeline:** Includes `pytest` test coverage and GitHub Actions continuous integration on every push.

## Local Development & Testing
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest           # Runs unit & endpoint tests
python app.py    # Starts Flask server on http://localhost:5000
```
