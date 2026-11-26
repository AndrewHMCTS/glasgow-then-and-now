import { useEffect, useRef, useState, type FormEvent, type ReactNode } from "react";
import { api } from "../api/client";
import { describeAction, parseAction, splitCitations, type MapAction } from "../lib/mapActions";
import { formatDate } from "../lib/timeFilter";
import type { ChatMapState, ChatStatus, PhotoFeature } from "../types";

interface Props {
  mapState: ChatMapState;
  onAction: (action: MapAction) => void;
  onOpenPhoto: (photo: PhotoFeature) => void;
}

interface Turn {
  role: "user" | "assistant";
  text: string;
  notes: string[];
  error?: string;
}

const EXAMPLES = [
  "Show me Saltmarket in the 1870s",
  "Which decades are best covered around Glasgow Cross?",
  "What's the oldest photo near here?",
];

const photoCache = new Map<number, Promise<PhotoFeature | null>>();
function loadPhoto(id: number): Promise<PhotoFeature | null> {
  let p = photoCache.get(id);
  if (!p) {
    p = api.photo(id).catch(() => null);
    photoCache.set(id, p);
  }
  return p;
}

function PhotoChip({ id, onOpen }: { id: number; onOpen: (f: PhotoFeature) => void }) {
  const [photo, setPhoto] = useState<PhotoFeature | null | undefined>(undefined);
  useEffect(() => {
    let live = true;
    loadPhoto(id).then((f) => live && setPhoto(f));
    return () => {
      live = false;
    };
  }, [id]);
  if (photo === undefined) return <span className="chip loading">photo #{id}…</span>;
  if (photo === null) return <span className="chip missing">photo #{id}</span>;
  const p = photo.properties;
  return (
    <span className="chip">
      <button type="button" onClick={() => onOpen(photo)} title="Show on the map">
        {p.rights === "open" && p.thumb_url ? (
          <img src={p.thumb_url} alt="" loading="lazy" />
        ) : (
          <span className="chip-link-only">Link only</span>
        )}
        <span className="chip-text">
          <strong>{p.title}</strong>
          <span>{formatDate(p)}</span>
        </span>
      </button>
      <small>
        {p.rights === "open" ? (
          <>
            {p.attribution} · {p.licence}
          </>
        ) : (
          <a href={p.page_url} target="_blank" rel="noopener">
            View at source ↗
          </a>
        )}
      </small>
    </span>
  );
}

/** Very small formatter: paragraphs, "- " bullets and **bold**. */
function renderText(text: string, key: string): ReactNode[] {
  return text
    .split(/(\*\*[^*]+\*\*)/g)
    .map((seg, i) =>
      seg.startsWith("**") && seg.endsWith("**") && seg.length > 4 ? (
        <strong key={`${key}-${i}`}>{seg.slice(2, -2)}</strong>
      ) : (
        seg
      ),
    );
}

function Reply({
  text,
  streaming,
  onOpen,
}: {
  text: string;
  streaming: boolean;
  onOpen: (f: PhotoFeature) => void;
}) {
  // Hide a half-streamed "[[photo:12" until it is complete.
  const shown = streaming ? text.replace(/\[\[[^\]]*\]?$/, "") : text;
  const parts = splitCitations(shown);
  return (
    <div className="reply">
      {parts.map((part, i) =>
        part.kind === "photo" ? (
          <PhotoChip key={i} id={part.id} onOpen={onOpen} />
        ) : (
          <span key={i}>{renderText(part.text, String(i))}</span>
        ),
      )}
    </div>
  );
}

export function ChatPanel({ mapState, onAction, onOpenPhoto }: Props) {
  const [open, setOpen] = useState(false);
  const [status, setStatus] = useState<ChatStatus | null>(null);
  const [turns, setTurns] = useState<Turn[]>([]);
  const [draft, setDraft] = useState("");
  const [busy, setBusy] = useState(false);
  const conversationId = useRef<string | null>(null);
  const abort = useRef<AbortController | null>(null);
  const log = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (open && status === null)
      api
        .chatStatus()
        .then(setStatus)
        .catch(() => setStatus({ configured: false, model: null }));
  }, [open, status]);

  useEffect(() => {
    log.current?.scrollTo({ top: log.current.scrollHeight });
  }, [turns]);

  const updateLast = (fn: (t: Turn) => Turn) =>
    setTurns((ts) => (ts.length ? [...ts.slice(0, -1), fn(ts[ts.length - 1])] : ts));

  async function send(message: string) {
    const text = message.trim();
    if (!text || busy) return;
    setDraft("");
    setBusy(true);
    setTurns((ts) => [
      ...ts,
      { role: "user", text, notes: [] },
      { role: "assistant", text: "", notes: [] },
    ]);
    const ctrl = new AbortController();
    abort.current = ctrl;
    try {
      await api.chat(
        { conversation_id: conversationId.current, message: text, map_state: mapState },
        (e) => {
          const data = e.data as Record<string, unknown>;
          if (e.event === "meta") conversationId.current = String(data.conversation_id);
          else if (e.event === "text")
            updateLast((t) => ({ ...t, text: t.text + String(data.delta) }));
          else if (e.event === "action") {
            const action = parseAction(data);
            if (!action) return;
            onAction(action);
            updateLast((t) => ({ ...t, notes: [...t.notes, describeAction(action)] }));
          } else if (e.event === "error")
            updateLast((t) => ({ ...t, error: String(data.message) }));
          else if (e.event === "unconfigured") setStatus({ configured: false, model: null });
        },
        ctrl.signal,
      );
    } catch (err) {
      if (!ctrl.signal.aborted)
        updateLast((t) => ({ ...t, error: err instanceof Error ? err.message : "Chat failed" }));
    } finally {
      setBusy(false);
      abort.current = null;
    }
  }

  function onSubmit(e: FormEvent) {
    e.preventDefault();
    void send(draft);
  }

  function reset() {
    abort.current?.abort();
    conversationId.current = null;
    setTurns([]);
  }

  if (!open)
    return (
      <button type="button" className="card ask-button" onClick={() => setOpen(true)}>
        <span aria-hidden>✦</span> Ask about this map
      </button>
    );

  return (
    <section className="card chat" aria-label="Ask about the map">
      <header>
        <h2>Ask the map</h2>
        <div>
          {turns.length > 0 && (
            <button type="button" className="linkish" onClick={reset}>
              New chat
            </button>
          )}
          <button
            type="button"
            className="close"
            aria-label="Close chat"
            onClick={() => setOpen(false)}
          >
            ×
          </button>
        </div>
      </header>
      <div className="chat-log" ref={log} aria-live="polite">
        {status && !status.configured ? (
          <p className="empty">
            Chat is off. Add <code>ANTHROPIC_API_KEY</code> to <code>.env</code> and restart the api
            container.
          </p>
        ) : turns.length === 0 ? (
          <div className="chat-empty">
            <p>Ask about places, years or photos. I can move the map for you.</p>
            {EXAMPLES.map((q) => (
              <button key={q} type="button" onClick={() => void send(q)} disabled={!status}>
                {q}
              </button>
            ))}
          </div>
        ) : (
          turns.map((t, i) =>
            t.role === "user" ? (
              <p key={i} className="turn user">
                {t.text}
              </p>
            ) : (
              <div key={i} className="turn assistant">
                {t.notes.map((n, j) => (
                  <small key={j} className="note">
                    ↳ {n}
                  </small>
                ))}
                {t.text ? (
                  <Reply
                    text={t.text}
                    streaming={busy && i === turns.length - 1}
                    onOpen={onOpenPhoto}
                  />
                ) : (
                  busy && i === turns.length - 1 && !t.error && <span className="typing">…</span>
                )}
                {t.error && <p className="hint error">{t.error}</p>}
              </div>
            ),
          )
        )}
      </div>
      <form onSubmit={onSubmit} className="chat-input">
        <input
          value={draft}
          onChange={(e) => setDraft(e.target.value)}
          placeholder="e.g. What did Trongate look like in 1900?"
          aria-label="Ask a question"
          maxLength={1000}
          disabled={status?.configured === false}
        />
        {busy ? (
          <button type="button" onClick={() => abort.current?.abort()}>
            Stop
          </button>
        ) : (
          <button type="submit" disabled={!draft.trim() || status?.configured === false}>
            Ask
          </button>
        )}
      </form>
      <small className="chat-foot">
        Answers by Claude from this archive. It can make mistakes; check the sources.
      </small>
    </section>
  );
}
