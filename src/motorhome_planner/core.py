"""ARA 1822 — Motorhome Route Planner. Pure domain core, standard library only."""
import math

AGENT = "ara1822"
PORT = 18220
DEMO = {'vehicle_height_m': 3.1, 'max_drive_km_per_day': 320, 'stops': [{'name': 'Lagoa Serena', 'km_from_start': 0, 'height_limit_m': 4.0, 'hookups': ['water', 'power', 'sewer'], 'fee_per_night': 45, 'nights': 2}, {'name': 'Ponte Baixa', 'km_from_start': 210, 'height_limit_m': 2.9, 'hookups': ['power'], 'fee_per_night': 30, 'nights': 1}, {'name': 'Serra Alta', 'km_from_start': 560, 'height_limit_m': 3.6, 'hookups': ['water', 'power'], 'fee_per_night': 55, 'nights': 3}, {'name': 'Vale do Rio', 'km_from_start': 790, 'height_limit_m': 4.2, 'hookups': [], 'fee_per_night': 0, 'nights': 1}, {'name': 'Praia do Farol', 'km_from_start': 1040, 'height_limit_m': 3.8, 'hookups': ['water', 'power', 'sewer'], 'fee_per_night': 70, 'nights': 4}]}

def _num(obj, key):
    try:
        v = float(obj[key])
    except (KeyError, TypeError, ValueError):
        raise ValueError(f"missing or invalid number: {key}")
    if not math.isfinite(v):
        raise ValueError(f"not finite: {key}")
    return v

def _clean(v):
    return int(v) if float(v) == int(v) else round(float(v), 2)

def _warn(warnings, code):
    if code not in warnings:
        warnings.append(code)

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    height = _num(data, "vehicle_height_m"); max_day = _num(data, "max_drive_km_per_day")
    if height <= 0 or max_day <= 0:
        raise ValueError("vehicle_height_m and max_drive_km_per_day must be positive")
    stops = data.get("stops")
    if not isinstance(stops, list) or not stops:
        raise ValueError("stops must be a non-empty list")
    stops = sorted(stops, key=lambda s: _num(s, "km_from_start"))
    rows, warnings, total_cost, nights, hookup_nights, prev = [], [], 0.0, 0, 0, None
    longest = 0.0
    for s in stops:
        km = _num(s, "km_from_start"); limit = _num(s, "height_limit_m")
        fee = _num(s, "fee_per_night"); n = int(_num(s, "nights"))
        if km < 0 or limit <= 0 or fee < 0 or n < 0:
            raise ValueError("stop values must be non-negative (height limit positive)")
        if prev is not None and km == prev:
            raise ValueError("two stops share the same km_from_start")
        leg = 0.0 if prev is None else km - prev; prev = km
        longest = max(longest, leg)
        hooks = s.get("hookups") or []
        if not isinstance(hooks, list):
            raise ValueError("hookups must be a list")
        status = "ok"
        if limit < height:
            status = "blocked"; _warn(warnings, "w_height_blocked")
        if leg > max_day:
            _warn(warnings, "w_long_leg")
            if status == "ok": status = "caution"
        if n > 0 and fee > 0 and not hooks:
            _warn(warnings, "w_no_hookups")
        cost = round(fee * n, 2); total_cost += cost; nights += n
        if "water" in hooks and "power" in hooks: hookup_nights += n
        rows.append({"name": str(s.get("name", "?")), "km_from_start": _clean(km),
                     "leg_km": _clean(leg), "status": status,
                     "hookups": "+".join(hooks) if hooks else "—", "cost": _clean(cost)})
    total_km = _num(stops[-1], "km_from_start") - _num(stops[0], "km_from_start")
    verdict = "blocked" if "w_height_blocked" in warnings else ("caution" if warnings else "ready")
    metrics = [
        {"key": "total_km", "value": _clean(total_km), "unit": "km"},
        {"key": "nights", "value": nights, "unit": ""},
        {"key": "total_cost", "value": _clean(total_cost), "unit": ""},
        {"key": "hookup_pct", "value": round(100 * hookup_nights / nights) if nights else 0, "unit": "%"},
        {"key": "longest_leg_km", "value": _clean(longest), "unit": "km"},
        {"key": "driving_days", "value": math.ceil(total_km / max_day) if total_km else 0, "unit": ""}]
    return {"agent": AGENT, "verdict": verdict, "metrics": metrics,
            "warnings": warnings, "rows": rows}


def chart_svg(result=None):
    """Deterministic bar chart of the demo rows (leg_km)."""
    result = result or analyze(DEMO)
    rows = result["rows"]; field = "leg_km"
    vals = [float(r[field]) for r in rows]
    lo = min(0.0, min(vals)); hi = max(vals) if max(vals) > lo else lo + 1
    W, H, base, top = 920, 480, 400, 70
    zero_y = base - (0 - lo) / (hi - lo) * (base - top)
    bw = min(110, (W - 140) // max(1, len(rows)) - 24)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">',
             f'<rect width="{W}" height="{H}" fill="#0a1220"/>',
             f'<text x="46" y="44" font-family="sans-serif" font-size="26" font-weight="bold" fill="#eef6ff">ARA 1822 — Leg distance per stop (km)</text>',
             f'<line x1="46" y1="{zero_y:.1f}" x2="{W-40}" y2="{zero_y:.1f}" stroke="#ffffff" stroke-opacity=".35"/>']
    for i, (r, v) in enumerate(zip(rows, vals)):
        x = 70 + i * ((W - 140) // max(1, len(rows)))
        y = base - (v - lo) / (hi - lo) * (base - top)
        y0, y1 = min(y, zero_y), max(y, zero_y)
        parts.append(f'<rect x="{x}" y="{y0:.1f}" width="{bw}" height="{max(3, y1-y0):.1f}" rx="10" fill="#facc15"/>')
        parts.append(f'<text x="{x+bw/2:.0f}" y="{y0-10:.1f}" text-anchor="middle" font-family="sans-serif" font-size="19" font-weight="bold" fill="#eef6ff">{v:g}</text>')
        name = str(r["name"])[:18].replace("&", "&amp;").replace("<", "&lt;")
        parts.append(f'<text x="{x+bw/2:.0f}" y="{base+30}" text-anchor="middle" font-family="sans-serif" font-size="15" fill="#b9d2ea">{name}</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
