import type { MapLayer } from "../types";

/** "auto" follows the timeline year; otherwise a specific layer id chosen by the user. */
export type HistoricChoice = "auto" | string;

export const MIN_YEAR = 1840;
export const MAX_YEAR = new Date().getFullYear();
/** At or after this year the modern basemap alone represents "now". */
export const NOW_THRESHOLD = 2000;

export const ERA_TICKS = [1850, 1875, 1900, 1925, 1950, 1975, 2000, MAX_YEAR];

/**
 * The historic map for a year. Among layers covering it, prefer the most detailed (highest
 * maxzoom), because users look at street level. Break ties with the narrowest date range.
 */
export function pickLayer(year: number, layers: MapLayer[]): MapLayer | null {
  if (year >= NOW_THRESHOLD) return null;
  const candidates = layers.filter((l) => l.year_start <= year && year <= l.year_end);
  if (candidates.length === 0) return null;
  const span = (l: MapLayer) => l.year_end - l.year_start;
  return candidates.reduce((best, l) =>
    l.maxzoom > best.maxzoom || (l.maxzoom === best.maxzoom && span(l) < span(best)) ? l : best,
  );
}

/** Resolve the user's historic-map choice into the layer to draw. */
export function resolveHistoric(
  choice: HistoricChoice,
  year: number,
  layers: MapLayer[],
): MapLayer | null {
  if (choice === "auto") return pickLayer(year, layers);
  return layers.find((l) => l.id === choice) ?? pickLayer(year, layers);
}

/**
 * A city-wide layer to draw underneath a partial one (e.g. a town plan that only covers the centre),
 * so the map isn't blank beyond its edges. Matches the timeline year when it falls inside the
 * partial layer's range, otherwise the partial layer's own start year.
 */
export function pickBase(main: MapLayer | null, year: number, layers: MapLayer[]): MapLayer | null {
  if (!main?.partial) return null;
  // Match the era of the map being shown, not the timeline, when the user pinned another era.
  const era = main.year_start <= year && year <= main.year_end ? year : main.year_start;
  const pool = layers.filter(
    (l) => !l.partial && l.id !== main.id && l.year_start <= era && era <= l.year_end,
  );
  if (pool.length === 0) return null;
  return pool.reduce((best, l) => (l.maxzoom > best.maxzoom ? l : best));
}

export function decadeColour(year: number): string {
  // Sepia (old) → teal (recent), so markers read as "age" at a glance.
  const stops: [number, string][] = [
    [1850, "#7a4a1d"],
    [1900, "#b0702c"],
    [1930, "#c9a227"],
    [1960, "#5f9e6e"],
    [1990, "#2a7f9e"],
  ];
  let colour = stops[0][1];
  for (const [y, c] of stops) if (year >= y) colour = c;
  return colour;
}
