import { useEffect, useRef, useState, type PointerEvent as ReactPointerEvent } from "react";
import maplibregl from "maplibre-gl";
import type { MapLayer } from "../types";
import { setRasterStack } from "./rasterStack";

interface Props {
  /** The main (modern) map; the overlay mirrors its camera. */
  main: maplibregl.Map;
  layer: MapLayer;
  base: MapLayer | null;
}

/**
 * Swipe compare: a second, non-interactive map showing only the historic layer, laid over the
 * main map and clipped to the left of a draggable divider. All panning and clicking goes to the
 * main map underneath, so photo markers stay clickable on the modern side.
 */
export function CompareOverlay({ main, layer, base }: Props) {
  const container = useRef<HTMLDivElement>(null);
  const mapRef = useRef<maplibregl.Map | null>(null);
  const [split, setSplit] = useState(0.5); // fraction of the width showing the old map
  const dragging = useRef(false);

  useEffect(() => {
    if (!container.current) return;
    const overlay = new maplibregl.Map({
      container: container.current,
      style: {
        version: 8,
        sources: {},
        layers: [{ id: "bg", type: "background", paint: { "background-color": "#efe8da" } }],
      },
      center: main.getCenter(),
      zoom: main.getZoom(),
      bearing: main.getBearing(),
      pitch: main.getPitch(),
      interactive: false,
      attributionControl: false,
    });
    mapRef.current = overlay;
    const sync = () =>
      overlay.jumpTo({
        center: main.getCenter(),
        zoom: main.getZoom(),
        bearing: main.getBearing(),
        pitch: main.getPitch(),
      });
    main.on("move", sync);
    return () => {
      main.off("move", sync);
      overlay.remove();
      mapRef.current = null;
    };
  }, [main]);

  // Swap the historic raster(s) when the chosen layer changes.
  useEffect(() => {
    const overlay = mapRef.current;
    if (!overlay) return;
    const stack = [base, layer].filter((l): l is MapLayer => l !== null);
    const apply = () => setRasterStack(overlay, stack, 1);
    if (overlay.isStyleLoaded()) apply();
    else overlay.once("load", apply);
  }, [layer, base]);

  function onPointer(e: ReactPointerEvent<HTMLDivElement>) {
    if (!dragging.current) return;
    const frac = e.clientX / window.innerWidth;
    setSplit(Math.min(0.95, Math.max(0.05, frac)));
  }

  const pct = `${split * 100}%`;
  return (
    <>
      <div
        ref={container}
        className="compare-map"
        style={{ clipPath: `inset(0 calc(100% - ${pct}) 0 0)` }}
        aria-hidden
      />
      <div
        className="compare-divider"
        style={{ left: pct }}
        role="slider"
        aria-label="Drag to compare the old and modern maps"
        aria-valuemin={5}
        aria-valuemax={95}
        aria-valuenow={Math.round(split * 100)}
        tabIndex={0}
        onKeyDown={(e) => {
          if (e.key === "ArrowLeft") setSplit((s) => Math.max(0.05, s - 0.05));
          if (e.key === "ArrowRight") setSplit((s) => Math.min(0.95, s + 0.05));
        }}
        onPointerDown={(e) => {
          dragging.current = true;
          e.currentTarget.setPointerCapture(e.pointerId);
        }}
        onPointerMove={onPointer}
        onPointerUp={(e) => {
          dragging.current = false;
          e.currentTarget.releasePointerCapture(e.pointerId);
        }}
      >
        <span className="compare-handle">⟷</span>
      </div>
      <div className="compare-label left" style={{ right: `calc(100% - ${pct} + 12px)` }}>
        {layer.name}
        <a href="https://maps.nls.uk/" target="_blank" rel="noopener">
          © National Library of Scotland (CC BY 3.0)
        </a>
      </div>
      <div className="compare-label right" style={{ left: `calc(${pct} + 12px)` }}>
        Today
      </div>
    </>
  );
}
