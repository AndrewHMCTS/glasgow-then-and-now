import { useEffect, useMemo, useState } from "react";
import { api } from "./api/client";
import { ChatPanel } from "./components/ChatPanel";
import { MapControls } from "./components/MapControls";
import { MapView, type Bbox } from "./components/MapView";
import { SearchBar } from "./components/SearchBar";
import { SidePanel } from "./components/SidePanel";
import { TimeSlider } from "./components/TimeSlider";
import { type HistoricChoice, pickBase, resolveHistoric } from "./lib/eras";
import { applyAction, type MapAction } from "./lib/mapActions";
import { nearby, rankForYear, yearWindow } from "./lib/timeFilter";
import type {
  Basemap,
  ChatMapState,
  GeocodeResult,
  LngLat,
  MapLayer,
  PhotoCollection,
  PhotoFeature,
  ViewMode,
} from "./types";

const EMPTY: PhotoCollection = { type: "FeatureCollection", features: [] };
const NEARBY_M = 250;
const FALLBACK_BASEMAP: Basemap = {
  id: "light",
  name: "Light",
  style: "https://tiles.openfreemap.org/styles/positron",
};

interface Selection {
  at: LngLat;
  label: string | null;
  focusedId: number | null;
  bearing: number | null;
}

function statusText(mode: ViewMode, historic: MapLayer | null, hasLayers: boolean): string {
  if (!hasLayers) return "Historic maps are off (add MAPTILER_KEY to .env)";
  if (mode === "modern") return "Showing today's map";
  if (!historic) return "No historic map covers this year, showing today's map";
  return mode === "compare"
    ? `Comparing ${historic.name} with today`
    : `Historic map: ${historic.name}`;
}

export default function App() {
  const [year, setYear] = useState(1960);
  const [halfWidth, setHalfWidth] = useState(10);
  const [opacity, setOpacity] = useState(0.85);
  const [mode, setMode] = useState<ViewMode>("old");
  const [historicChoice, setHistoricChoice] = useState<HistoricChoice>("auto");
  const [layers, setLayers] = useState<MapLayer[]>([]);
  const [basemaps, setBasemaps] = useState<Basemap[]>([FALLBACK_BASEMAP]);
  const [basemapId, setBasemapId] = useState("light");
  const [bbox, setBbox] = useState<Bbox | null>(null);
  const [zoom, setZoom] = useState(14);
  const [photos, setPhotos] = useState<PhotoCollection>(EMPTY);
  const [selected, setSelected] = useState<Selection | null>(null);
  const [flyTo, setFlyTo] = useState<{
    center: LngLat;
    bbox: Bbox | null;
    zoom?: number;
    key: number;
  } | null>(null);

  const [from, to] = yearWindow(year, halfWidth);
  const historic = useMemo(
    () => resolveHistoric(historicChoice, year, layers),
    [historicChoice, year, layers],
  );
  const historicBase = useMemo(() => pickBase(historic, year, layers), [historic, year, layers]);
  const basemap = basemaps.find((b) => b.id === basemapId) ?? basemaps[0];

  useEffect(() => {
    api
      .layers()
      .then(setLayers)
      .catch(() => setLayers([]));
    api
      .basemaps()
      .then((b) => b.length && setBasemaps(b))
      .catch(() => undefined);
  }, []);

  // Debounced fetch of photos for the current view and time window.
  useEffect(() => {
    if (!bbox) return;
    const ctrl = new AbortController();
    const t = setTimeout(() => {
      api
        .photos(bbox, from, to, ctrl.signal)
        .then(setPhotos)
        .catch(() => undefined);
    }, 250);
    return () => {
      clearTimeout(t);
      ctrl.abort();
    };
  }, [bbox, from, to]);

  const near = useMemo(
    () => (selected ? rankForYear(nearby(photos.features, selected.at, NEARBY_M), year) : []),
    [photos, selected, year],
  );

  function onSearch(r: GeocodeResult) {
    const at = { lng: r.lon, lat: r.lat };
    setFlyTo({ center: at, bbox: r.bbox, key: Date.now() });
    setSelected({
      at,
      label: r.display_name.split(",").slice(0, 2).join(","),
      focusedId: null,
      bearing: null,
    });
  }

  const mapState: ChatMapState = {
    year,
    window: halfWidth,
    lat: bbox ? (bbox[1] + bbox[3]) / 2 : 55.8609,
    lon: bbox ? (bbox[0] + bbox[2]) / 2 : -4.2514,
    zoom,
    mode,
    historic_layer: historic?.name ?? null,
    selected: selected
      ? { lat: selected.at.lat, lon: selected.at.lng, label: selected.label }
      : null,
  };

  function onChatAction(action: MapAction) {
    const patch = applyAction(action, new Set(layers.map((l) => l.id)));
    if (patch.year !== undefined) setYear(patch.year);
    if (patch.halfWidth !== undefined) setHalfWidth(patch.halfWidth);
    if (patch.mode !== undefined) setMode(patch.mode);
    if (patch.historicChoice !== undefined) setHistoricChoice(patch.historicChoice);
    if (patch.flyTo)
      setFlyTo({
        center: { lng: patch.flyTo.lon, lat: patch.flyTo.lat },
        bbox: null,
        zoom: patch.flyTo.zoom,
        key: Date.now(),
      });
    if (patch.openPhotoId !== undefined)
      api
        .photo(patch.openPhotoId)
        .then(openPhoto)
        .catch(() => undefined);
  }

  function openPhoto(f: PhotoFeature) {
    const [lng, lat] = f.geometry.coordinates;
    setFlyTo({ center: { lng, lat }, bbox: null, zoom: Math.max(zoom, 16), key: Date.now() });
    const { year_start, year_end } = f.properties;
    if (year_end < from || year_start > to) setYear(Math.round((year_start + year_end) / 2));
    onPhotoClick(f);
  }

  function onPhotoClick(f: PhotoFeature) {
    const [lng, lat] = f.geometry.coordinates;
    setSelected({
      at: { lng, lat },
      label: f.properties.street ?? f.properties.title,
      focusedId: f.properties.id,
      bearing: f.properties.bearing,
    });
  }

  return (
    <div className="app">
      <MapView
        basemapStyle={basemap.style}
        mode={mode}
        historic={historic}
        historicBase={historicBase}
        opacity={opacity}
        photos={photos}
        selected={selected?.at ?? null}
        flyTo={flyTo}
        onBoundsChange={(b, z) => {
          setBbox(b);
          setZoom(z);
        }}
        onPhotoClick={onPhotoClick}
        onMapClick={(at) => setSelected({ at, label: null, focusedId: null, bearing: null })}
      />
      <SearchBar onSelect={onSearch} />
      <ChatPanel mapState={mapState} onAction={onChatAction} onOpenPhoto={openPhoto} />
      {selected && (
        <SidePanel
          at={selected.at}
          label={selected.label}
          photos={near}
          focusedId={selected.focusedId}
          focusedBearing={selected.bearing}
          windowLabel={`${from}–${to}`}
          onClose={() => setSelected(null)}
        />
      )}
      <TimeSlider
        year={year}
        onYear={setYear}
        halfWidth={halfWidth}
        onHalfWidth={setHalfWidth}
        status={statusText(mode, historic, layers.length > 0)}
        photoCount={photos.features.length}
      >
        <MapControls
          mode={mode}
          onMode={setMode}
          layers={layers}
          historicChoice={historicChoice}
          onHistoricChoice={setHistoricChoice}
          activeHistoric={resolveHistoric("auto", year, layers)}
          basemaps={basemaps}
          basemapId={basemap.id}
          onBasemap={setBasemapId}
          opacity={opacity}
          onOpacity={setOpacity}
        />
      </TimeSlider>
    </div>
  );
}
