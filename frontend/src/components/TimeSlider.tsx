import type { ReactNode } from "react";
import { ERA_TICKS, MAX_YEAR, MIN_YEAR } from "../lib/eras";

interface Props {
  year: number;
  onYear: (y: number) => void;
  halfWidth: number;
  onHalfWidth: (w: number) => void;
  status: string;
  photoCount: number;
  /** Map view controls, shown on the same bar. */
  children?: ReactNode;
}

export function TimeSlider(p: Props) {
  const pct = (y: number) => ((y - MIN_YEAR) / (MAX_YEAR - MIN_YEAR)) * 100;
  return (
    <div className="timeline card">
      <div className="timeline-head">
        <div className="year" aria-live="polite">
          {p.year}
        </div>
        <div className="era">
          {p.status}
          <span className="count"> · {p.photoCount} photos in view</span>
        </div>
        <label className="ctl">
          Photos from
          <select
            value={p.halfWidth}
            onChange={(e) => p.onHalfWidth(Number(e.target.value))}
            aria-label="Photo date window"
          >
            <option value={2}>±2 yrs</option>
            <option value={5}>±5 yrs</option>
            <option value={10}>±10 yrs</option>
            <option value={25}>±25 yrs</option>
          </select>
        </label>
      </div>
      {p.children}
      <div className="slider-wrap">
        <input
          className="slider"
          type="range"
          min={MIN_YEAR}
          max={MAX_YEAR}
          step={1}
          value={p.year}
          onChange={(e) => p.onYear(Number(e.target.value))}
          aria-label="Year"
        />
        <div className="ticks" aria-hidden>
          {ERA_TICKS.map((t) => (
            <button
              key={t}
              style={{ left: `${pct(t)}%` }}
              onClick={() => p.onYear(t)}
              tabIndex={-1}
            >
              {t === MAX_YEAR ? "Now" : t}
            </button>
          ))}
        </div>
      </div>
    </div>
  );
}
