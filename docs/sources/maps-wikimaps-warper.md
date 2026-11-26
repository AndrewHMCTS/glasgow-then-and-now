# Wikimedia Commons: Wikimaps Warper

## Summary
The Commons Map Warper (https://warper.wmflabs.org) georeferences Commons map files. A title search for "Glasgow" (https://warper.wmflabs.org/maps?query=Glasgow&field=title) returned only two maps:
- "Insurance Plan of Glasgow Vol. V; sheet 212-1 BL 147559.tiff" (id 8302): **unrectified**.
- "Railway Map Edinburgh Glasgow District 1915.jpg" (id 4478): 17 control points, regional railway map.

## Licence
Taken from each Commons file page, usually public domain or CC. The Warper search page shows no licence text.

## Rights value
Decide per file from its Commons licence. Today there is no usable Glasgow layer.

## Access
Warper maps expose tiles as `https://warper.wmflabs.org/maps/tile/{id}/{z}/{x}/{y}.png` (the standard Map Warper pattern). This was **not verified**, because no suitable Glasgow map exists. No key is needed.

## Geodata
Control points, rectified per map.

## Dates
From the Commons file metadata.

## Coverage
Effectively none at street level for Glasgow.

## Recommendation
**Skip for now.** One future option is to rectify the BL Goad insurance plans of Glasgow (about 1880s–1950s, building level) on the Warper, but only after checking each Commons file's licence.
