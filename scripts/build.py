#!/usr/bin/env python3
"""Build the MCP Registry static site by injecting registry data into the HTML template."""

import json
import os
import glob

def load_registry():
    entries = []
    for path in sorted(glob.glob("registry/*.json")):
        with open(path) as f:
            entries.append(json.load(f))
    return entries

def build():
    entries = load_registry()
    print(f"Loaded {len(entries)} registry entries")
    
    with open("web/index.html") as f:
        html = f.read()
    
    data_json = json.dumps(entries, indent=2)
    html = html.replace("REGISTRY_DATA", data_json)
    
    os.makedirs("dist", exist_ok=True)
    with open("dist/index.html", "w") as f:
        f.write(html)
    
    # Also output registry.json as a machine-readable catalog
    with open("dist/registry.json", "w") as f:
        json.dump(entries, f, indent=2)
    
    print(f"Built dist/index.html and dist/registry.json")
    print(f"Registry has {len(entries)} servers")

if __name__ == "__main__":
    build()
