import { useState, type FormEvent } from "react";
import { api } from "../api/client";
import type { GeocodeResult } from "../types";

interface Props {
  onSelect: (r: GeocodeResult) => void;
}

/** Shorten "Buchanan Street, Dundas Lane, St Enoch, City Centre, Glasgow, ..." for the list. */
function shortName(r: GeocodeResult): string {
  return r.display_name.split(",").slice(0, 3).join(",");
}

export function SearchBar({ onSelect }: Props) {
  const [q, setQ] = useState("");
  const [results, setResults] = useState<GeocodeResult[]>([]);
  const [chosen, setChosen] = useState(0);
  const [showOthers, setShowOthers] = useState(false);
  const [status, setStatus] = useState<"idle" | "loading" | "error" | "empty">("idle");

  async function submit(e: FormEvent) {
    e.preventDefault();
    const query = q.trim();
    if (query.length < 2) return;
    setStatus("loading");
    setShowOthers(false);
    try {
      // Default to Glasgow when the user types just a street name.
      const withCity = /,/.test(query) ? query : `${query}, Glasgow`;
      const found = await api.geocode(withCity);
      setResults(found);
      setStatus(found.length ? "idle" : "empty");
      // Go straight to the best match; other matches stay one click away.
      if (found.length) choose(found, 0);
    } catch {
      setStatus("error");
    }
  }

  function choose(list: GeocodeResult[], i: number) {
    setChosen(i);
    setShowOthers(false);
    onSelect(list[i]);
  }

  const others = results.length - 1;
  return (
    <div className="search card">
      <div className="brand">
        <span className="brand-mark">⟲</span> Then <em>&amp;</em> Now
      </div>
      <form onSubmit={submit} role="search">
        <input
          aria-label="Search a street and city"
          placeholder="Street, city (e.g. Buchanan Street, Glasgow)"
          value={q}
          onChange={(e) => setQ(e.target.value)}
        />
        <button type="submit" disabled={status === "loading"}>
          {status === "loading" ? "…" : "Go"}
        </button>
      </form>
      {status === "error" && <p className="hint error">Search is unavailable right now.</p>}
      {status === "empty" && <p className="hint">No matches. Try adding the city.</p>}
      {status === "idle" && results.length === 0 && (
        <p className="hint">Search a street, or click anywhere on the map.</p>
      )}
      {results.length > 0 && (
        <p className="hint">
          Showing <strong>{shortName(results[chosen])}</strong>
          {others > 0 && (
            <>
              {" · "}
              <button
                type="button"
                className="linkish"
                aria-expanded={showOthers}
                onClick={() => setShowOthers(!showOthers)}
              >
                {showOthers ? "hide" : `${others} other match${others > 1 ? "es" : ""}`}
              </button>
            </>
          )}
        </p>
      )}
      {showOthers && (
        <ul className="results">
          {results.map((r, i) =>
            i === chosen ? null : (
              <li key={`${r.lat},${r.lon}`}>
                <button type="button" onClick={() => choose(results, i)}>
                  {shortName(r)}
                </button>
              </li>
            ),
          )}
        </ul>
      )}
    </div>
  );
}
