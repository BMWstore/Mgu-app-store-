# MGU App Studio curated source

This repository is the main curated MGU Store source. It keeps one app per title and head-unit variant. Browser and RideTube use their official Releases sources, which the Studio adds automatically; they are intentionally not duplicated here.

The vehicle reads `mgu-repo.json` from `main`. Apps with release packages download them through the car's configured internet proxy and verify the upstream size and SHA-256 before installation. Source-built apps use the included upstream build files.

The BMW OAP SDK is not included. It is supplied by the vehicle's installed donor app during builds. Upstream notices and license files are retained in the selected source closure.

`tools/build_unified_source.py` in MGU App Studio generates this tree from the checked AQ source archive and verified release catalog. Review `CURATION-REPORT.txt` before publishing changes.
