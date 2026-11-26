import type maplibregl from "maplibre-gl";
import type { MapLayer } from "../types";

const PREFIX = "historic-";

/**
 * Replace the historic raster stack on a map: `stack` is drawn bottom-to-top (e.g. a city-wide
 * base, then a partial town plan over it). Layers are inserted below `beforeId` when given.
 */
export function setRasterStack(
  map: maplibregl.Map,
  stack: MapLayer[],
  opacity: number,
  beforeId?: string,
) {
  for (const layer of map.getStyle()?.layers ?? []) {
    if (layer.id.startsWith(PREFIX)) map.removeLayer(layer.id);
  }
  for (const id of Object.keys(map.getStyle()?.sources ?? {})) {
    if (id.startsWith(PREFIX)) map.removeSource(id);
  }
  stack.forEach((l, i) => {
    const id = `${PREFIX}${i}`;
    map.addSource(id, {
      type: "raster",
      tiles: [l.url],
      tileSize: 256,
      maxzoom: l.maxzoom,
      attribution: l.attribution,
    });
    map.addLayer(
      { id, type: "raster", source: id, paint: { "raster-opacity": opacity } },
      beforeId && map.getLayer(beforeId) ? beforeId : undefined,
    );
  });
}

export function setRasterOpacity(map: maplibregl.Map, opacity: number) {
  for (const layer of map.getStyle()?.layers ?? []) {
    if (layer.id.startsWith(PREFIX)) map.setPaintProperty(layer.id, "raster-opacity", opacity);
  }
}
