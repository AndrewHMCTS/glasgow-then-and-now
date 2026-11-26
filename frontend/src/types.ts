export type Rights = "open" | "link_only";

export interface PhotoProps {
  id: number;
  source: string;
  title: string;
  description: string | null;
  year_start: number;
  year_end: number;
  date_precision: string;
  /** How the point was obtained: the file's own coordinates, the depicted place, or a geocoded street. */
  location_precision: "exact" | "depicted" | "street";
  bearing: number | null;
  street: string | null;
  city: string;
  image_url: string | null;
  thumb_url: string | null;
  page_url: string;
  licence: string;
  attribution: string;
  rights: Rights;
}

export interface PhotoFeature {
  type: "Feature";
  geometry: { type: "Point"; coordinates: [number, number] };
  properties: PhotoProps;
}

export interface PhotoCollection {
  type: "FeatureCollection";
  features: PhotoFeature[];
}

export interface MapLayer {
  id: string;
  name: string;
  year_start: number;
  year_end: number;
  url: string;
  attribution: string;
  maxzoom: number;
  /** Covers only part of the city; a city-wide layer is drawn underneath. */
  partial?: boolean;
}

export interface GeocodeResult {
  display_name: string;
  lat: number;
  lon: number;
  bbox: [number, number, number, number] | null;
}

export interface NowImage {
  id: string;
  thumb_url: string;
  captured_at: number | null;
  lat: number;
  lon: number;
  compass_angle: number | null;
  is_pano: boolean;
  distance_m: number;
  faces_target: boolean;
  page_url: string;
}

export interface NowResponse {
  provider: "mapillary";
  configured: boolean;
  images: NowImage[];
  attribution: string;
}

export interface LngLat {
  lng: number;
  lat: number;
}

export interface Basemap {
  id: string;
  name: string;
  style: string;
}

/** Which map fills the screen: the historic OS map, today's map, or a side-by-side swipe. */
export type ViewMode = "old" | "modern" | "compare";

/** What the user is looking at; sent with each chat message. */
export interface ChatMapState {
  year: number;
  window: number;
  lat: number;
  lon: number;
  zoom: number;
  mode: ViewMode;
  historic_layer: string | null;
  selected: { lat: number; lon: number; label: string | null } | null;
}

export interface ChatStatus {
  configured: boolean;
  model: string | null;
}
