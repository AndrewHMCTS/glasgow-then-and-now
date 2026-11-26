import { describe, expect, it } from "vitest";
import { decadeColour, pickBase, pickLayer, resolveHistoric } from "./eras";
import type { MapLayer } from "../types";

const layer = (id: string, a: number, b: number, maxzoom = 16): MapLayer => ({
  id,
  name: id,
  year_start: a,
  year_end: b,
  url: "",
  attribution: "",
  maxzoom,
});
const layers = [
  layer("hills", 1885, 1903, 16),
  layer("six", 1888, 1913, 17),
  layer("25k", 1937, 1961, 16),
  layer("oneinch", 1955, 1961, 15),
];

describe("pickLayer", () => {
  it("prefers the most detailed covering layer", () => {
    expect(pickLayer(1895, layers)?.id).toBe("six");
    expect(pickLayer(1886, layers)?.id).toBe("hills");
    expect(pickLayer(1960, layers)?.id).toBe("25k");
  });
  it("breaks maxzoom ties with the narrowest range", () => {
    const tied = [layer("wide", 1900, 1950, 16), layer("narrow", 1920, 1930, 16)];
    expect(pickLayer(1925, tied)?.id).toBe("narrow");
  });
  it("returns null when no layer covers the year or it is modern", () => {
    expect(pickLayer(1925, layers)).toBeNull();
    expect(pickLayer(2010, layers)).toBeNull();
  });
});

describe("decadeColour", () => {
  it("changes with age", () => {
    expect(decadeColour(1860)).not.toBe(decadeColour(1965));
  });
});

describe("resolveHistoric", () => {
  it("follows the year on auto and honours an explicit choice", () => {
    expect(resolveHistoric("auto", 1960, layers)?.id).toBe("25k");
    expect(resolveHistoric("six", 1960, layers)?.id).toBe("six");
    expect(resolveHistoric("missing", 1960, layers)?.id).toBe("25k");
  });
});

describe("pickBase", () => {
  const plan = { ...layer("plan", 1857, 1887, 20), partial: true };
  const all = [...layers, plan, layer("first6", 1843, 1884, 16)];
  it("picks a city-wide layer under a partial one", () => {
    expect(pickLayer(1870, all)?.id).toBe("plan");
    expect(pickBase(plan, 1870, all)?.id).toBe("first6");
  });
  it("falls back to the partial layer's own era when pinned outside the year", () => {
    expect(pickBase(plan, 1960, all)?.id).toBe("first6");
  });
  it("returns null for city-wide layers", () => {
    expect(pickBase(layers[1], 1900, all)).toBeNull();
  });
});
