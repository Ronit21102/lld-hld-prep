import { useCallback, useEffect, useState } from 'react'

// Tiny data-fetching hook: { data, error, loading, reload }
export function useFetch(fn, deps = []) {
  const [state, set] = useState({ data: null, error: null, loading: true })
  const reload = useCallback(() => {
    set((s) => ({ ...s, loading: true }))
    fn().then((data) => set({ data, error: null, loading: false }))
        .catch((e) => set({ data: null, error: e.message, loading: false }))
  }, deps) // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(reload, [reload])
  return { ...state, reload }
}

export function Section({ title, right, children }) {
  return (
    <section className="card">
      <header><h2>{title}</h2>{right}</header>
      {children}
    </section>
  )
}

export const Err = ({ msg }) => (msg ? <p className="err">{msg}</p> : null)
export const Code = ({ v }) => <pre className="code">{typeof v === 'string' ? v : JSON.stringify(v, null, 2)}</pre>
export const Pct = ({ v }) => <span>{(v * 100).toFixed(1)}%</span>
export const Id = ({ v }) => <code title={v}>{v}</code>
export const Status = ({ v }) => <span className={`badge ${v}`}>{v}</span>
export const fmtTime = (s) => (s ? new Date(s).toLocaleString() : '—')

export function Table({ cols, rows, empty = 'Nothing yet', onRow }) {
  if (!rows?.length) return <p className="muted">{empty}</p>
  return (
    <table>
      <thead><tr>{cols.map((c) => <th key={c.h}>{c.h}</th>)}</tr></thead>
      <tbody>
        {rows.map((r, i) => (
          <tr key={r.id ?? i} onClick={onRow ? () => onRow(r) : undefined} className={onRow ? 'clickable' : ''}>
            {cols.map((c) => <td key={c.h}>{c.r(r)}</td>)}
          </tr>
        ))}
      </tbody>
    </table>
  )
}

// Form wrapper that handles submit state + error display.
export function Form({ onSubmit, submitLabel = 'Create', children }) {
  const [err, setErr] = useState(null)
  const [busy, setBusy] = useState(false)
  const handle = async (e) => {
    e.preventDefault(); setErr(null); setBusy(true)
    try { await onSubmit(new FormData(e.target)); e.target.reset() } catch (x) { setErr(x.message) } finally { setBusy(false) }
  }
  return (
    <form onSubmit={handle}>
      {children}
      <Err msg={err} />
      <button disabled={busy}>{busy ? 'Working…' : submitLabel}</button>
    </form>
  )
}
