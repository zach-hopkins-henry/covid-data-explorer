import os
import json
from pathlib import Path
from flask import Flask, render_template, request, abort

app = Flask(__name__)
GATEWAY_SECRET = os.environ.get("GATEWAY_SECRET", "demo-secret-2026")

@app.before_request
def enforce_gateway_only():
    if request.headers.get("X-Gateway-Secret") != GATEWAY_SECRET:
        abort(403, description="Direct access blocked. Please access this app through apigee-style-gateway.")

# Load coviddata.json once at startup
DATA_PATH = Path(__file__).parent / "data" / "coviddata.json"
with DATA_PATH.open("r", encoding="utf-8") as f:
    RAW_DATA = json.load(f)

GLOBAL_STATS = RAW_DATA.get("Global", {})
COUNTRIES_LIST = RAW_DATA.get("Countries", [])

# Index by uppercase 2-letter CountryCode for 0(1) exact lookup
COUNTRIES_BY_CODE = {
    c["CountryCode"].upper(): c
    for c in COUNTRIES_LIST
    if c.get("CountryCode")
}

@app.route("/", methods=["GET"])
def index():
    query = request.args.get("q", "").strip()
    result = None
    matches = []
    error = None

    if query:
        upper_q = query.upper()
        # 1. Exact 2-letter CountryCode match (e.g., "US, "AF", "DZ")
        if upper_q in COUNTRIES_BY_CODE:
            result = COUNTRIES_BY_CODE[upper_q]
        else:
            # 2. Fallback partial Country name match (e.g., "Albania", "Island")
            matches = [
                c for c in COUNTRIES_LIST
                if query.lower() in c.get("Country", "").lower()
            ]
            if len(matches) == 1:
                result = matches[0]
                matches = []
            elif not matches:
                error = f"No country found matching '{query}'."

    return render_template(
        "index.html",
        global_stats=GLOBAL_STATS,
        query=query,
        result=result,
        matches=matches,
        error=error,
        total_countries=len(COUNTRIES_LIST),
    )

if __name__ == "__main__":
    app.run(debug=True, port=5000)