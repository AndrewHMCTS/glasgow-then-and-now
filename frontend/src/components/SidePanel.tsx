import { useState } from "react";
import { NowViewer } from "./NowViewer";
import { ThenGallery } from "./ThenGallery";
import type { LngLat, PhotoFeature } from "../types";

interface Props {
  at: LngLat;
  label: string | null;
  photos: PhotoFeature[];
  focusedId: number | null;
  focusedBearing: number | null;
  windowLabel: string;
  onClose: () => void;
}

export function SidePanel(p: Props) {
  const [tab, setTab] = useState<"then" | "now">("then");
  return (
    <aside className="panel card" aria-label="Location details">
      <header>
        <div>
          <h2>{p.label ?? "Selected spot"}</h2>
          <small>
            {p.at.lat.toFixed(5)}, {p.at.lng.toFixed(5)}
          </small>
        </div>
        <button className="close" onClick={p.onClose} aria-label="Close panel">
          ×
        </button>
      </header>
      <div className="tabs" role="tablist">
        <button role="tab" aria-selected={tab === "then"} onClick={() => setTab("then")}>
          Then · {p.windowLabel} ({p.photos.length})
        </button>
        <button role="tab" aria-selected={tab === "now"} onClick={() => setTab("now")}>
          Now
        </button>
      </div>
      <div className="panel-body">
        {tab === "then" ? (
          <ThenGallery photos={p.photos} focusedId={p.focusedId} windowLabel={p.windowLabel} />
        ) : (
          <NowViewer at={p.at} bearing={p.focusedBearing} />
        )}
      </div>
    </aside>
  );
}
