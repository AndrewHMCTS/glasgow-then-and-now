import type { LngLat, PhotoFeature } from "../types";

export function yearWindow(year: number, halfWidth: number): [number, number] {
  return [year - halfWidth, year + halfWidth];
}

export function overlaps(f: PhotoFeature, from: number, to: number): boolean {
  return f.properties.year_start <= to && f.properties.year_end >= from;
}

export function distanceM(a: LngLat, b: LngLat): number {
  const R = 6371000;
  const rad = Math.PI / 180;
  const dLat = (b.lat - a.lat) * rad;
  const dLng = (b.lng - a.lng) * rad;
  const h =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(a.lat * rad) * Math.cos(b.lat * rad) * Math.sin(dLng / 2) ** 2;
  return 2 * R * Math.asin(Math.sqrt(h));
}

/** Photos near a point, closest first. */
export function nearby(features: PhotoFeature[], at: LngLat, radiusM: number): PhotoFeature[] {
  return features
    .map((f) => ({
      f,
      d: distanceM(at, { lng: f.geometry.coordinates[0], lat: f.geometry.coordinates[1] }),
    }))
    .filter(({ d }) => d <= radiusM)
    .sort((x, y) => x.d - y.d)
    .map(({ f }) => f);
}

export function formatDate(p: {
  year_start: number;
  year_end: number;
  date_precision: string;
}): string {
  if (p.date_precision === "circa") return `c.${(p.year_start + p.year_end) / 2}`;
  if (p.date_precision === "decade") return `${p.year_start}s`;
  if (p.year_start === p.year_end) return String(p.year_start);
  return `${p.year_start}–${p.year_end}`;
}

function midYear(f: PhotoFeature): number {
  return (f.properties.year_start + f.properties.year_end) / 2;
}

/**
 * Order photos for the "Then" list: closest in time to the chosen year first, then closest in
 * space. Input is assumed already distance-sorted (from `nearby`), and the sort is stable.
 */
export function rankForYear(features: PhotoFeature[], year: number): PhotoFeature[] {
  const yearGap = (f: PhotoFeature) => {
    const { year_start, year_end } = f.properties;
    if (year_start <= year && year <= year_end) return Math.abs(midYear(f) - year) / 10;
    return Math.min(Math.abs(year_start - year), Math.abs(year_end - year));
  };
  return [...features].sort((a, b) => yearGap(a) - yearGap(b));
}
