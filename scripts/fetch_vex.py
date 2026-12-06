"""Fetch live VEX Nationals results and save them as data.json.

Runs inside GitHub Actions. The VEX Events API token is read from the
VEX_TOKEN secret, so it never appears in the public website.
"""
import json, os, sys, time, urllib.request, datetime

API = "https://events.vex.com/api/v2"
SKUS = ["RE-VIQRC-26-4587", "RE-VIQRC-26-4588", "RE-V5RC-26-4589", "RE-V5RC-26-4591"]
TOKEN = os.environ["VEX_TOKEN"].strip()
EVENT_CACHE = {}


def get(path):
    req = urllib.request.Request(API + path, headers={"Authorization": "Bearer " + TOKEN, "Accept": "application/json", "User-Agent": "Mozilla/5.0 (Knox VEX Nationals dashboard)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        return json.load(r)


def get_all(path):
    sep = "&" if "?" in path else "?"
    first = get(f"{path}{sep}per_page=250&page=1")
    data = first.get("data", [])
    last = (first.get("meta") or {}).get("last_page") or 1
    for p in range(2, last + 1):
        data += get(f"{path}{sep}per_page=250&page={p}").get("data", [])
    return data


def event_info(sku):
    if sku not in EVENT_CACHE:
        e = get(f"/events?sku%5B%5D={sku}")["data"][0]
        EVENT_CACHE[sku] = (e["id"], e["divisions"][0]["id"])
    return EVENT_CACHE[sku]


def snapshot():
    out = {"at": datetime.datetime.now(datetime.timezone.utc).isoformat(), "events": []}
    for sku in SKUS:
        try:
            eid, div = event_info(sku)
            out["events"].append({
                "sku": sku,
                "m1": get_all(f"/events/{eid}/divisions/{div}/matches"),
                "m2": [],
                "rk": get_all(f"/events/{eid}/divisions/{div}/rankings"),
                "sk": get_all(f"/events/{eid}/skills"),
            })
        except Exception as ex:  # keep going with the other divisions
            print(f"{sku}: {ex}", file=sys.stderr)
    return out


if __name__ == "__main__":
    data = snapshot()
    if not data["events"]:
        sys.exit("No divisions could be read from VEX")
    with open(sys.argv[1] if len(sys.argv) > 1 else "data.json", "w") as f:
        json.dump(data, f, separators=(",", ":"))
    print(f"Saved {len(data['events'])} divisions at {data['at']}")
