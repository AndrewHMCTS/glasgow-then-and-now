/** Map actions sent by the chat agent, validated before they touch app state. */

import type { ViewMode } from "../types";
import { MAX_YEAR, MIN_YEAR } from "./eras";

export type MapAction =
  | { name: "set_time"; args: { year: number; window: number } }
  | { name: "fly_to"; args: { lat: number; lon: number; zoom: number; label: string | null } }
  | { name: "set_view"; args: { mode: ViewMode; layer_id: string | null } }
  | { name: "open_photo"; args: { id: number } };

export interface ActionPatch {
  year?: number;
  halfWidth?: number;
  mode?: ViewMode;
  historicChoice?: string;
  flyTo?: { lat: number; lon: number; zoom: number };
  openPhotoId?: number;
}

const WINDOWS = [2, 5, 10, 25];
const MODES: ViewMode[] = ["old", "modern", "compare"];

const num = (v: unknown): v is number => typeof v === "number" && Number.isFinite(v);
const clamp = (v: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, v));

/** Parse an untrusted action from the server. Returns null if it isn't one we understand. */
export function parseAction(raw: unknown): MapAction | null {
  if (typeof raw !== "object" || raw === null) return null;
  const { name, args } = raw as { name?: unknown; args?: Record<string, unknown> };
  if (typeof args !== "object" || args === null) return null;
  switch (name) {
    case "set_time":
      if (!num(args.year)) return null;
      return {
        name,
        args: {
          year: Math.round(clamp(args.year, MIN_YEAR, MAX_YEAR)),
          window: num(args.window) && WINDOWS.includes(args.window) ? args.window : 10,
        },
      };
    case "fly_to":
      if (!num(args.lat) || !num(args.lon) || Math.abs(args.lat) > 90 || Math.abs(args.lon) > 180)
        return null;
      return {
        name,
        args: {
          lat: args.lat,
          lon: args.lon,
          zoom: num(args.zoom) ? clamp(args.zoom, 10, 19) : 16,
          label: typeof args.label === "string" ? args.label.slice(0, 100) : null,
        },
      };
    case "set_view":
      if (!MODES.includes(args.mode as ViewMode)) return null;
      return {
        name,
        args: {
          mode: args.mode as ViewMode,
          layer_id: typeof args.layer_id === "string" ? args.layer_id : null,
        },
      };
    case "open_photo":
      return num(args.id) ? { name, args: { id: Math.trunc(args.id) } } : null;
    default:
      return null;
  }
}

/** The state change an action makes. Unknown layer ids fall back to matching the timeline. */
export function applyAction(action: MapAction, layerIds: ReadonlySet<string>): ActionPatch {
  switch (action.name) {
    case "set_time":
      return { year: action.args.year, halfWidth: action.args.window };
    case "fly_to":
      return { flyTo: { lat: action.args.lat, lon: action.args.lon, zoom: action.args.zoom } };
    case "set_view": {
      const id = action.args.layer_id;
      return { mode: action.args.mode, historicChoice: id && layerIds.has(id) ? id : "auto" };
    }
    case "open_photo":
      return { openPhotoId: action.args.id };
  }
}

const VIEW_NAMES: Record<ViewMode, string> = {
  old: "the old map",
  modern: "today's map",
  compare: "compare view",
};

/** A short note shown in the chat when Claude moves the map. */
export function describeAction(action: MapAction): string {
  switch (action.name) {
    case "set_time":
      return `Timeline set to ${action.args.year} ±${action.args.window}`;
    case "fly_to":
      return `Map moved${action.args.label ? ` to ${action.args.label}` : ""}`;
    case "set_view":
      return `Switched to ${VIEW_NAMES[action.args.mode]}`;
    case "open_photo":
      return "Opened a photo";
  }
}

export type ReplyPart = { kind: "text"; text: string } | { kind: "photo"; id: number };

/** Split a reply into text and [[photo:ID]] citations. */
export function splitCitations(text: string): ReplyPart[] {
  const parts: ReplyPart[] = [];
  const re = /\[\[photo:(\d+)\]\]/g;
  let last = 0;
  for (const m of text.matchAll(re)) {
    if (m.index > last) parts.push({ kind: "text", text: text.slice(last, m.index) });
    parts.push({ kind: "photo", id: Number(m[1]) });
    last = m.index + m[0].length;
  }
  if (last < text.length) parts.push({ kind: "text", text: text.slice(last) });
  return parts;
}
