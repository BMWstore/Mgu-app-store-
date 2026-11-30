# MGU App Studio curated source

This repository is the main curated MGU Store source. It keeps one app per title and head-unit variant. Browser and RideTube use their official Releases sources, which the Studio adds automatically; they are intentionally not duplicated here.

The Store already includes IterioDev's `car-apps` source. Seats, Turn View, and Drive Recorder are intentionally left to that source so the Store uses the publisher's current packages instead of stale copies here. For HUD Widgets, add `bimmer-lab/apps`; for Lap Record and Lucky Sevens, add `aurelmarius/bmw-games` and choose **Releases**. Those source repos provide the individual app packages without downloading this whole curated tree for each install.

The [asloocod/bmw-mgu-apps-public](https://github.com/asloocod/bmw-mgu-apps-public) snapshot adds HUD Turn Signals, Engine Warm-up, Rear-Wheel Drive and Strobe. The last two can send diagnostic commands to vehicle controllers: Rear-Wheel Drive is documented for compatible X5 G05/X6 G06 vehicles with VIP `0F2520`; Strobe is for a closed area only and its supported lighting hardware is model-dependent. Check each app's Russian description and upstream README before installing. Rear-Wheel Drive overlaps the xDrive-off control in Advokat Engine Config.

The vehicle reads `mgu-repo.json` from `main`. Apps with release packages download them through the car's configured internet proxy and verify the upstream size and SHA-256 before installation. Source-built apps use the included upstream build files.

The BMW OAP SDK is not included. It is supplied by the vehicle's installed donor app during builds. Upstream notices and license files are retained in the selected source closure.

`tools/build_unified_source.py` in MGU App Studio generates the AQ-curated base; reviewed additions from other public projects are kept under `apps/_sources/` and registered in `mgu-repo.json`. Review `CURATION-REPORT.txt` before publishing changes.
