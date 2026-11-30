#!/usr/bin/env python3
"""Split the world districts GeoJSON into <ISO3>/<number>.geojson files.

Each output file is a FeatureCollection holding exactly one district feature,
with properties copied unchanged. Single-district countries (id "XXX-AL",
at-large) are written as XXX/1.geojson.

Usage: python3 scripts/split_world_geojson.py [input.geojson] [output_dir]
"""
import json
import os
import sys

src = sys.argv[1] if len(sys.argv) > 1 else "world_districts_2020s_1.geojson"
out = sys.argv[2] if len(sys.argv) > 2 else "."

with open(src, encoding="utf-8") as fh:
    features = json.load(fh)["features"]

written = set()
for feat in features:
    country, num = feat["properties"]["id"].split("-", 1)
    if num == "AL":
        num = "0"
    path = os.path.join(out, country, f"{int(num)}.geojson")
    if path in written:
        sys.exit(f"duplicate output path: {path}")
    written.add(path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump({"type": "FeatureCollection", "features": [feat]}, fh,
                  ensure_ascii=False, separators=(",", ":"))
        fh.write("\n")

print(f"wrote {len(written)} files for "
      f"{len({os.path.dirname(p) for p in written})} countries")
