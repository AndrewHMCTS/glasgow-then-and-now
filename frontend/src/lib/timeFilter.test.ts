import { describe, expect, it } from "vitest";
import { distanceM, formatDate, nearby, overlaps, rankForYear, yearWindow } from "./timeFilter";
import type { PhotoFeature } from "../types";

const photo = (id: number, lng: number, lat: number, a: number, b: number): PhotoFeature => ({
  type: "Feature",
  geometry: { type: "Point", coordinates: [lng, lat] },
  properties: {
    id,
    source: "t",
    title: `p${id}`,
    description: null,
    year_start: a,
    year_end: b,
    date_precision: "year",
    location_precision: "exact",
    bearing: null,
    street: null,
    city: "Glasgow",
    image_url: null,
    thumb_url: null,
    page_url: "",
    licence: "",
    attribution: "",
    rights: "open",
  },
});

describe("time filtering", () => {
  it("windows and overlaps", () => {
    const [from, to] = yearWindow(1960, 5);
    expect([from, to]).toEqual([1955, 1965]);
    expect(overlaps(photo(1, 0, 0, 1950, 1959), from, to)).toBe(true);
    expect(overlaps(photo(1, 0, 0, 1900, 1910), from, to)).toBe(false);
  });
});

describe("nearby", () => {
  it("filters by radius and sorts closest first", () => {
    const at = { lng: -4.2514, lat: 55.8609 };
    const far = photo(1, -4.3, 55.9, 1960, 1960);
    const close = photo(2, -4.2515, 55.8609, 1960, 1960);
    const mid = photo(3, -4.253, 55.8612, 1960, 1960);
    expect(nearby([far, mid, close], at, 300).map((f) => f.properties.id)).toEqual([2, 3]);
    expect(distanceM(at, at)).toBe(0);
  });
});

describe("formatDate", () => {
  it("formats precisions", () => {
    expect(formatDate({ year_start: 1905, year_end: 1915, date_precision: "circa" })).toBe(
      "c.1910",
    );
    expect(formatDate({ year_start: 1950, year_end: 1959, date_precision: "decade" })).toBe(
      "1950s",
    );
    expect(formatDate({ year_start: 1901, year_end: 1905, date_precision: "range" })).toBe(
      "1901–1905",
    );
  });
});

describe("rankForYear", () => {
  it("puts photos nearest the chosen year first, keeping distance order for ties", () => {
    const a = photo(1, 0, 0, 1985, 1985);
    const b = photo(2, 0, 0, 1962, 1962);
    const c = photo(3, 0, 0, 1950, 1959);
    const d = photo(4, 0, 0, 1962, 1962);
    expect(rankForYear([a, b, c, d], 1960).map((f) => f.properties.id)).toEqual([3, 2, 4, 1]);
  });
});
