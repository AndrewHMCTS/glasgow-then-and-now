import { useEffect, useState } from "react";
import { api } from "../api/client";
import type { LngLat, NowResponse } from "../types";

interface Props {
  at: LngLat;
  /** Compass bearing of the historic photo, when known, to match the camera direction. */
  bearing: number | null;
}

export function NowViewer({ at, bearing }: Props) {
  const [data, setData] = useState<NowResponse | null>(null);
  const [error, setError] = useState(false);
  const [index, setIndex] = useState(0);

  useEffect(() => {
    const ctrl = new AbortController();
    setData(null);
    setError(false);
    setIndex(0);
    api
      .now(at.lat, at.lng, bearing, ctrl.signal)
      .then(setData)
      .catch((e: unknown) => {
        if (!(e instanceof DOMException && e.name === "AbortError")) setError(true);
      });
    return () => ctrl.abort();
  }, [at.lat, at.lng, bearing]);

  const external = (
    <p className="links">
      Open this spot in{" "}
      <a
        href={`https://www.mapillary.com/app/?lat=${at.lat}&lng=${at.lng}&z=18`}
        target="_blank"
        rel="noopener"
      >
        Mapillary
      </a>{" "}
      or{" "}
      <a
        href={`https://www.google.com/maps/@?api=1&map_action=pano&viewpoint=${at.lat},${at.lng}`}
        target="_blank"
        rel="noopener"
      >
        Google Street View
      </a>
    </p>
  );

  if (error) return <div className="now empty">Couldn't load street-level imagery. {external}</div>;
  if (!data) return <div className="now loading">Looking for street-level imagery…</div>;
  if (!data.configured)
    return (
      <div className="now empty">
        Add <code>MAPILLARY_TOKEN</code> to <code>.env</code> to see imagery here. {external}
      </div>
    );
  if (data.images.length === 0)
    return <div className="now empty">No Mapillary imagery within ~130 m. {external}</div>;

  const img = data.images[index];
  const captured = img.captured_at ? new Date(img.captured_at).getFullYear() : null;
  return (
    <figure className="now">
      <a href={img.page_url} target="_blank" rel="noopener" className="now-img">
        <img src={img.thumb_url} alt={`Street-level view ${Math.round(img.distance_m)} m away`} />
        <span className={`badge ${img.faces_target ? "good" : ""}`}>
          {img.is_pano ? "360° view" : img.faces_target ? "Facing this spot" : "Nearby view"}
        </span>
      </a>
      <figcaption>
        <div className="nav">
          <button
            disabled={index === 0}
            onClick={() => setIndex(index - 1)}
            aria-label="Previous image"
          >
            ‹
          </button>
          <span>
            {index + 1}/{data.images.length} · {Math.round(img.distance_m)} m away
            {captured ? ` · ${captured}` : ""}
          </span>
          <button
            disabled={index === data.images.length - 1}
            onClick={() => setIndex(index + 1)}
            aria-label="Next image"
          >
            ›
          </button>
        </div>
        <small>{data.attribution}</small>
        {external}
      </figcaption>
    </figure>
  );
}
