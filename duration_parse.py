#!/usr/bin/env python3
"""duration_parse - Parse and format human-readable durations."""
import sys, re

UNITS = {"ns":1e-9,"us":1e-6,"ms":1e-3,"s":1,"sec":1,"m":60,"min":60,"h":3600,"hr":3600,"hour":3600,"d":86400,"day":86400,"w":604800,"week":604800,"mo":2592000,"month":2592000,"y":31536000,"year":31536000}

def parse(s):
    s = s.strip().lower()
    total = 0
    for m in re.finditer(r"(\d+\.?\d*)\s*([a-z]+)", s):
        val, unit = float(m[1]), m[2].rstrip("s")
        if unit in UNITS: total += val * UNITS[unit]
        else: raise ValueError(f"Unknown unit: {unit}")
    return total

def fmt(secs):
    if secs < 0: return "-" + fmt(-secs)
    parts = []
    for name, div in [("y",31536000),("d",86400),("h",3600),("m",60)]:
        if secs >= div:
            n = int(secs // div); secs -= n * div; parts.append(f"{n}{name}")
    if secs > 0 or not parts:
        parts.append(f"{secs:.1f}s" if secs != int(secs) else f"{int(secs)}s")
    return " ".join(parts)

def convert(s, to_unit):
    secs = parse(s)
    if to_unit in UNITS: return secs / UNITS[to_unit.rstrip("s")]
    return secs

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: duration_parse.py <parse|format|convert> <value> [unit]"); sys.exit(1)
    cmd = sys.argv[1]
    if cmd == "parse": print(f"{parse(sys.argv[2]):.6f} seconds")
    elif cmd == "format": print(fmt(float(sys.argv[2])))
    elif cmd == "convert": print(f"{convert(sys.argv[2], sys.argv[3]):.6f} {sys.argv[3]}")
