"""Fetch raw inputs (anonymous public URLs). Idempotent; records sha256 + size in data/MANIFEST.tsv."""
import hashlib, os, subprocess, sys
STATES = ["alabama", "mississippi", "south-carolina", "tennessee"]
OSM_SNAP = "230101"  # Geofabrik dated extract = OSM as of 2023-01-01 (before test window)
YEARS = list(range(2016, 2025))
URLS = [(f"https://static.nhtsa.gov/nhtsa/downloads/FARS/{y}/National/FARS{y}NationalCSV.zip", f"data/fars/FARS{y}NationalCSV.zip") for y in YEARS]
URLS += [("https://www2.census.gov/geo/tiger/GENZ2022/shp/cb_2022_us_county_500k.zip", "data/census/cb_2022_us_county_500k.zip")]
URLS += [(f"https://download.geofabrik.de/north-america/us/{s}-{OSM_SNAP}.osm.pbf", f"data/osm/{s}-{OSM_SNAP}.osm.pbf") for s in STATES]
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def main():
    rows = []
    for u, p in URLS:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        if not os.path.exists(p) or os.path.getsize(p) < 5000:
            subprocess.run(["curl", "-sSfL", "--retry", "3", "-o", p, u], check=True)
        rows.append(f"{u}\t{p}\t{os.path.getsize(p)}\t{sha(p)}")
        print(rows[-1], flush=True)
    with open("data/MANIFEST.tsv", "w") as f: f.write("url\tpath\tbytes\tsha256\n" + "\n".join(rows) + "\n")
if __name__ == "__main__": main()
