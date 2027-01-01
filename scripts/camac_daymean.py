"""Turn the EPA HydroNet daily-mean water level file for the Camac at Killeen Road (station 09035,
"All data DayMean TS", complete_daymean.zip or the .csv inside it) into rivers/camac/killeen-daymean.json.

The EPA's bot check blocks scripts, so the file is saved by hand from https://epawebapp.epa.ie/Hydronet/#09035
(Download tab). Data: South Dublin County Council via EPA HydroNet, CC BY 4.0.

    python scripts/camac_daymean.py path/to/complete_daymean.zip
"""
import io, json, os, sys, zipfile

STAFF_ZERO = 44.169   # metres above sea level (Malin), so levels are shown as on the gauge

def read(path):
    if path.lower().endswith(".zip"):
        z = zipfile.ZipFile(path)
        return z.read(z.namelist()[0]).decode("utf-8", "replace")
    return open(path, encoding="utf-8").read()

def main(path, out):
    days = []
    for line in read(path).splitlines():
        if not line or line.startswith("#"):
            continue
        p = line.split(";")
        try:
            days.append([p[0][:10], round(float(p[1]) - STAFF_ZERO, 3), p[2][:1] if len(p) > 2 else ""])
        except (IndexError, ValueError):
            continue
    json.dump(dict(station="09035", name="Killeen Road, River Camac", unit="m above staff zero",
                   staff_zero_m_od=STAFF_ZERO, source="South Dublin County Council via EPA HydroNet, CC BY 4.0",
                   first=days[0][0], last=days[-1][0], days=days),
              open(out, "w", encoding="utf-8"), separators=(",", ":"))
    print("wrote", out, len(days), days[0][0], days[-1][0])

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else os.path.join("rivers", "camac", "killeen-daymean.json"))
