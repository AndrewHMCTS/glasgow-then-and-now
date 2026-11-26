import { useEffect, useMemo, useRef, useState } from "react";
import maplibregl, { type GeoJSONSource, type MapMouseEvent } from "maplibre-gl";
import "maplibre-gl/dist/maplibre-gl.css";
import { decadeColour } from "../lib/eras";
import { CompareOverlay } from "./CompareOverlay";
import { setRasterOpacity, setRasterStack } from "./rasterStack";
import type { LngLat, MapLayer, PhotoCollection, PhotoFeature, ViewMode } from "../types";

const GLASGOW: [number, number] = [-4.2514, 55.8609];
const PHOTO_ATTRIBUTION =
  'Photos: <a href="https://commons.wikimedia.org/" target="_blank" rel="noopener">Wikimedia Commons</a> contributors';

export type Bbox = [number, number, number, number];

interface Props {
  basemapStyle: string;
  mode: ViewMode;
  historic: MapLayer | null;
  /** City-wide layer drawn under a partial `historic` layer. */
  historicBase: MapLayer | null;
  opacity: number;
  photos: PhotoCollection;
  selected: LngLat | null;
  flyTo: { center: LngLat; bbox: Bbox | null; zoom?: number; key: number } | null;
  onBoundsChange: (bbox: Bbox, zoom: number) => void;
  onPhotoClick: (photo: PhotoFeature) => void;
  onMapClick: (at: LngLat) => void;
}

function withColours(fc: PhotoCollection): PhotoCollection {
  return {
    ...fc,
    features: fc.features.map((f) => ({
      ...f,
      properties: { ...f.properties, colour: decadeColour(f.properties.year_start) },
    })),
  };
}

/** Photo source + layers. Called after every style load, since setStyle wipes custom layers. */
function addPhotoLayers(map: maplibregl.Map) {
  map.addSource("photos", {
    type: "geojson",
    data: { type: "FeatureCollection", features: [] },
    cluster: true,
    clusterRadius: 40,
    clusterMaxZoom: 16,
    attribution: PHOTO_ATTRIBUTION,
  });
  map.addLayer({
    id: "photo-clusters",
    type: "circle",
    source: "photos",
    filter: ["has", "point_count"],
    paint: {
      "circle-color": "#3b2f2a",
      "circle-opacity": 0.85,
      "circle-radius": ["step", ["get", "point_count"], 14, 10, 18, 50, 24],
      "circle-stroke-color": "#f3e9d8",
      "circle-stroke-width": 2,
    },
  });
  map.addLayer({
    id: "photo-cluster-count",
    type: "symbol",
    source: "photos",
    filter: ["has", "point_count"],
    layout: { "text-field": "{point_count_abbreviated}", "text-size": 12 },
    paint: { "text-color": "#f3e9d8" },
  });
  map.addLayer({
    id: "photo-points",
    type: "circle",
    source: "photos",
    filter: ["!", ["has", "point_count"]],
    paint: {
      "circle-radius": 7,
      // link-only items: hollow marker (we can only link out to them)
      "circle-color": [
        "case",
        ["==", ["get", "rights"], "link_only"],
        "#ffffff",
        ["get", "colour"],
      ],
      "circle-stroke-color": [
        "case",
        ["==", ["get", "rights"], "link_only"],
        ["get", "colour"],
        "#ffffff",
      ],
      "circle-stroke-width": ["case", ["==", ["get", "rights"], "link_only"], 3, 1.5],
    },
  });
}

export function MapView(props: Props) {
  const container = useRef<HTMLDivElement>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);
  const markerRef = useRef<maplibregl.Marker | null>(null);
  const styleRef = useRef(props.basemapStyle);
  const handlers = useRef(props);
  // Bumped on every style load; effects that add sources/layers depend on it.
  const [styleKey, setStyleKey] = useState(0);
  const [mapForOverlay, setMapForOverlay] = useState<maplibregl.Map | null>(null);

  useEffect(() => {
    handlers.current = props;
  });

  // Create the map once.
  useEffect(() => {
    if (!container.current) return;
    const map = new maplibregl.Map({
      container: container.current,
      style: styleRef.current,
      center: GLASGOW,
      zoom: 14,
      attributionControl: { compact: false },
    });
    mapRef.current = map;
    map.addControl(new maplibregl.NavigationControl({ visualizePitch: true }), "top-right");
    map.addControl(new maplibregl.ScaleControl({ unit: "metric" }), "bottom-left");

    const emitBounds = () => {
      const b = map.getBounds();
      handlers.current.onBoundsChange(
        [b.getWest(), b.getSouth(), b.getEast(), b.getNorth()],
        map.getZoom(),
      );
    };

    map.on("style.load", () => {
      addPhotoLayers(map);
      setStyleKey((k) => k + 1);
    });
    map.once("load", () => {
      setMapForOverlay(map);
      emitBounds();
    });
    map.on("moveend", emitBounds);

    map.on("click", "photo-clusters", async (e) => {
      const feature = e.features?.[0];
      if (!feature) return;
      const src = map.getSource("photos") as GeoJSONSource;
      const zoom = await src.getClusterExpansionZoom(feature.properties.cluster_id as number);
      const [lng, lat] = (feature.geometry as GeoJSON.Point).coordinates;
      map.easeTo({ center: [lng, lat], zoom });
    });

    map.on("click", "photo-points", (e) => {
      const id = e.features?.[0]?.properties?.id as number | undefined;
      const photo = handlers.current.photos.features.find((f) => f.properties.id === id);
      if (photo) handlers.current.onPhotoClick(photo);
    });

    map.on("click", (e: MapMouseEvent) => {
      const layers = ["photo-points", "photo-clusters"].filter((id) => map.getLayer(id));
      const hits = layers.length ? map.queryRenderedFeatures(e.point, { layers }) : [];
      if (hits.length === 0) handlers.current.onMapClick({ lng: e.lngLat.lng, lat: e.lngLat.lat });
    });

    for (const id of ["photo-points", "photo-clusters"]) {
      map.on("mouseenter", id, () => (map.getCanvas().style.cursor = "pointer"));
      map.on("mouseleave", id, () => (map.getCanvas().style.cursor = ""));
    }

    return () => {
      map.remove();
      mapRef.current = null;
      setMapForOverlay(null);
    };
  }, []);

  // Switch the modern basemap. style.load then re-adds photos and the historic overlay.
  useEffect(() => {
    const map = mapRef.current;
    if (!map || styleRef.current === props.basemapStyle) return;
    styleRef.current = props.basemapStyle;
    map.setStyle(props.basemapStyle);
  }, [props.basemapStyle]);

  // Historic overlay on the main map: only in "old" mode (compare draws it in its own map).
  const stack = useMemo(
    () =>
      props.mode === "old"
        ? [props.historicBase, props.historic].filter((l): l is MapLayer => l !== null)
        : [],
    [props.mode, props.historic, props.historicBase],
  );
  useEffect(() => {
    const map = mapRef.current;
    if (!map || styleKey === 0) return;
    setRasterStack(map, stack, handlers.current.opacity, "photo-clusters");
  }, [stack, styleKey]);

  useEffect(() => {
    const map = mapRef.current;
    if (map && styleKey > 0) setRasterOpacity(map, props.opacity);
  }, [props.opacity, styleKey]);

  useEffect(() => {
    const src = mapRef.current?.getSource("photos") as GeoJSONSource | undefined;
    if (src) src.setData(withColours(props.photos) as GeoJSON.FeatureCollection);
  }, [props.photos, styleKey]);

  useEffect(() => {
    const map = mapRef.current;
    if (!map) return;
    if (!props.selected) {
      markerRef.current?.remove();
      markerRef.current = null;
      return;
    }
    const at: [number, number] = [props.selected.lng, props.selected.lat];
    if (markerRef.current) markerRef.current.setLngLat(at);
    else markerRef.current = new maplibregl.Marker({ color: "#c0392b" }).setLngLat(at).addTo(map);
  }, [props.selected]);

  useEffect(() => {
    const map = mapRef.current;
    if (!map || !props.flyTo) return;
    const { bbox, center, zoom } = props.flyTo;
    if (bbox)
      map.fitBounds(
        [
          [bbox[0], bbox[1]],
          [bbox[2], bbox[3]],
        ],
        { padding: 80, maxZoom: 17 },
      );
    else map.flyTo({ center: [center.lng, center.lat], zoom: zoom ?? 17 });
  }, [props.flyTo]);

  return (
    <>
      <div ref={container} className="map" aria-label="Map of Glasgow" role="region" />
      {props.mode === "compare" && mapForOverlay && props.historic && (
        <CompareOverlay main={mapForOverlay} layer={props.historic} base={props.historicBase} />
      )}
    </>
  );
}
