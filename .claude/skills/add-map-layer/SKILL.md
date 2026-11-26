---
name: add-map-layer
description: Add a historic XYZ map overlay (NLS/MapTiler or other) to the timeline. Use when the user wants another historic map era or city.
---
# Add a historic map layer

1. Confirm the licence (NLS via MapTiler is CC BY 3.0 with attribution "© National Library of Scotland") and the tile URL template.
2. Add an entry to `backend/data/map_layers.yaml`:
   ```yaml
   - id: uk-osgb25k1937
     name: OS 1:25,000 Provisional
     year_start: 1937
     year_end: 1961
     url: https://api.maptiler.com/tiles/uk-osgb25k1937/{z}/{x}/{y}.jpg?key={MAPTILER_KEY}
     attribution: '<a href="https://maps.nls.uk/">© National Library of Scotland</a> (CC BY 3.0)'
     maxzoom: 16
     requires_key: MAPTILER_KEY
   ```
   `{MAPTILER_KEY}` is substituted server-side by `/api/layers`. Layers whose key is missing are omitted.
3. The timeline picks the layer whose range contains the selected year (narrowest range wins). Check `frontend/src/lib/eras.ts` if the eras need new ticks.
4. Verify with `curl -s localhost:8000/api/layers | jq`, then drag the slider in the UI.
