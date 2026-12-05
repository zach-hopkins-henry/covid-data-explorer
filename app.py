import json
from pathlib import Path
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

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

def lookup_country(query: str):
    upper_q = query.upper()
    if upper_q in COUNTRIES_BY_CODE:
        return COUNTRIES_BY_CODE[upper_q], [], None
    matches = [
        c for c in COUNTRIES_LIST
        if query.lower() in c.get("Country", "").lower()
    ]
    if len(matches) == 1:
        return matches[0], [], None
    if not matches:
        return None, [], f"No country found matching '{query}'."
    return None, matches, None

@app.route("/", methods=["GET"])
def index():
    query = request.args.get("q", "").strip()
    result, matches, error = lookup_country(query) if query else (None, [], None)
    return render_template(
        "index.html",
        global_stats=GLOBAL_STATS,
        query=query,
        result=result,
        matches=matches,
        error=error,
        total_countries=len(COUNTRIES_LIST),
    )

# Clean JSON endpoint called by apigee-style-gateway
@app.route("/api/covid", methods=["GET"])
def api_covid():
    query = request.args.get("q", "").strip()
    if not query:
        return jsonify({"error": "Missing query parameter 'q'"}), 400
    result, matches, error = lookup_country(query)
    if error:
        return jsonify({"error": error}), 404
    return jsonify({"query": query, "result": result, "matches": matches})

if __name__ == "__main__":
    app.run(debug=True, port=5000)