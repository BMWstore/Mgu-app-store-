import hashlib, json, os, pathlib, sys, tempfile, urllib.request

def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: fetch_release.py <app directory>")
    app_dir = pathlib.Path(sys.argv[1])
    meta = json.loads((app_dir / "artifact.json").read_text(encoding="utf-8"))
    url, expected_size, expected_sha = meta["url"], int(meta["size"]), meta["sha256"].lower()
    req = urllib.request.Request(url, headers={"User-Agent": "MGU-App-Studio-unified-source/1"})
    with urllib.request.urlopen(req, timeout=90) as response:
        data = response.read(expected_size + 1)
    if len(data) != expected_size or hashlib.sha256(data).hexdigest() != expected_sha:
        raise SystemExit("Upstream package size or SHA-256 did not match the curated catalog")
    output_dir = pathlib.Path(os.environ.get("MGU_OUT", ""))
    output_dir.mkdir(parents=True, exist_ok=True)
    out = output_dir / meta["name"]
    out.write_bytes(data)
    print("Verified upstream package:", meta["name"])

if __name__ == "__main__":
    main()
