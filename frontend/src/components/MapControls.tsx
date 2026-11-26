import type { HistoricChoice } from "../lib/eras";
import type { Basemap, MapLayer, ViewMode } from "../types";

interface Props {
  mode: ViewMode;
  onMode: (m: ViewMode) => void;
  layers: MapLayer[];
  historicChoice: HistoricChoice;
  onHistoricChoice: (c: HistoricChoice) => void;
  activeHistoric: MapLayer | null;
  basemaps: Basemap[];
  basemapId: string;
  onBasemap: (id: string) => void;
  opacity: number;
  onOpacity: (o: number) => void;
}

const MODES: { id: ViewMode; label: string; title: string }[] = [
  { id: "old", label: "Old map", title: "Historic Ordnance Survey map over today's map" },
  { id: "modern", label: "Modern map", title: "Today's map only" },
  { id: "compare", label: "Compare", title: "Drag a divider between the old and modern maps" },
];

export function MapControls(p: Props) {
  const noHistoric = p.layers.length === 0;
  return (
    <div className="map-controls">
      <div className="segmented" role="radiogroup" aria-label="Map view">
        {MODES.map((m) => (
          <button
            key={m.id}
            role="radio"
            aria-checked={p.mode === m.id}
            title={m.title}
            disabled={m.id !== "modern" && noHistoric}
            onClick={() => p.onMode(m.id)}
          >
            {m.label}
          </button>
        ))}
      </div>

      {p.mode !== "modern" && !noHistoric && (
        <label className="ctl">
          Old map
          <select
            value={p.historicChoice}
            onChange={(e) => p.onHistoricChoice(e.target.value)}
            aria-label="Which historic map"
          >
            <option value="auto">
              Match timeline{p.activeHistoric ? ` (${p.activeHistoric.name})` : " (none)"}
            </option>
            {p.layers.map((l) => (
              <option key={l.id} value={l.id}>
                {l.name}
              </option>
            ))}
          </select>
        </label>
      )}

      <label className="ctl">
        Modern map
        <select
          value={p.basemapId}
          onChange={(e) => p.onBasemap(e.target.value)}
          aria-label="Modern map style"
        >
          {p.basemaps.map((b) => (
            <option key={b.id} value={b.id}>
              {b.name}
            </option>
          ))}
        </select>
      </label>

      {p.mode === "old" && (
        <label className="ctl">
          Fade
          <input
            type="range"
            min={0}
            max={1}
            step={0.05}
            value={p.opacity}
            disabled={!p.activeHistoric}
            onChange={(e) => p.onOpacity(Number(e.target.value))}
            aria-label="Historic map opacity"
          />
        </label>
      )}
    </div>
  );
}
