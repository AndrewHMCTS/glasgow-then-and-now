import { formatDate } from "../lib/timeFilter";
import type { PhotoFeature } from "../types";

interface Props {
  photos: PhotoFeature[];
  focusedId: number | null;
  windowLabel: string;
}

export function ThenGallery({ photos, focusedId, windowLabel }: Props) {
  if (photos.length === 0)
    return (
      <p className="empty">
        No historic photos within 250 m for {windowLabel}. Try widening the window or moving the
        timeline.
      </p>
    );
  const ordered = focusedId
    ? [...photos].sort(
        (a, b) => Number(b.properties.id === focusedId) - Number(a.properties.id === focusedId),
      )
    : photos;
  return (
    <ul className="gallery">
      {ordered.map(({ properties: p }) => (
        <li key={p.id} className={p.id === focusedId ? "focused" : undefined}>
          {p.rights === "open" && p.thumb_url ? (
            <a href={p.page_url} target="_blank" rel="noopener">
              <img src={p.thumb_url} alt={p.title} loading="lazy" />
            </a>
          ) : (
            <a className="link-only" href={p.page_url} target="_blank" rel="noopener">
              <span>View at source ↗</span>
              <small>Image not reproduced: {p.licence}</small>
            </a>
          )}
          <div className="meta">
            <strong>{p.title}</strong>
            <span className="date">{formatDate(p)}</span>
            {p.location_precision !== "exact" && (
              <small className="location-precision">
                Approximate location (
                {p.location_precision === "street" ? "street" : "depicted place"})
              </small>
            )}
            {p.description && <p>{p.description}</p>}
            <small>
              {p.attribution} · {p.licence}
            </small>
          </div>
        </li>
      ))}
    </ul>
  );
}
