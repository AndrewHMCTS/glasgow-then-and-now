import { readSse, type SseEvent } from "../lib/sse";
import type {
  Basemap,
  ChatMapState,
  ChatStatus,
  GeocodeResult,
  MapLayer,
  NowResponse,
  PhotoCollection,
  PhotoFeature,
} from "../types";

async function getJson<T>(path: string, signal?: AbortSignal): Promise<T> {
  const resp = await fetch(path, { signal });
  if (!resp.ok) throw new Error(`${path} failed: ${resp.status}`);
  return (await resp.json()) as T;
}

export const api = {
  layers: () => getJson<MapLayer[]>("/api/layers"),
  photos: (
    bbox: [number, number, number, number],
    from: number,
    to: number,
    signal?: AbortSignal,
  ) =>
    getJson<PhotoCollection>(
      `/api/photos?${new URLSearchParams({ bbox: bbox.join(","), from: String(from), to: String(to), limit: "2000" })}`,
      signal,
    ),
  geocode: (q: string, signal?: AbortSignal) =>
    getJson<GeocodeResult[]>(`/api/geocode?${new URLSearchParams({ q })}`, signal),
  basemaps: () => getJson<Basemap[]>("/api/basemaps"),
  now: (lat: number, lon: number, bearing: number | null, signal?: AbortSignal) => {
    const params = new URLSearchParams({ lat: String(lat), lon: String(lon) });
    if (bearing !== null) params.set("bearing", String(bearing));
    return getJson<NowResponse>(`/api/now?${params}`, signal);
  },
  photo: (id: number, signal?: AbortSignal) => getJson<PhotoFeature>(`/api/photos/${id}`, signal),
  chatStatus: () => getJson<ChatStatus>("/api/chat/status"),
  /** Send one chat message; calls onEvent for each server-sent event until the reply ends. */
  chat: async (
    body: { conversation_id: string | null; message: string; map_state: ChatMapState },
    onEvent: (e: SseEvent) => void,
    signal?: AbortSignal,
  ): Promise<void> => {
    const resp = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(body),
      signal,
    });
    if (resp.status === 429) {
      const detail = ((await resp.json()) as { detail?: string }).detail;
      throw new Error(detail ?? "Too many questions. Try again shortly.");
    }
    if (!resp.ok) throw new Error(`Chat failed: ${resp.status}`);
    if (!resp.headers.get("content-type")?.startsWith("text/event-stream")) {
      onEvent({ event: "unconfigured", data: await resp.json() });
      return;
    }
    if (!resp.body) throw new Error("Chat failed: empty response");
    for await (const e of readSse(resp.body)) onEvent(e);
  },
};
