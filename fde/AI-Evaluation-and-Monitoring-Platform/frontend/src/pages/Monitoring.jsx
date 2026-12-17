import { useState } from 'react'
import { api } from '../api'
import { Err, Pct, Section, useFetch } from '../ui'

const DEFAULT_TH = { max_error_rate: 0.05, max_p95_ms: 5000, max_avg_cost_usd: 0.05 }

export default function Monitoring() {
  const workflows = useFetch(api.monitoring.workflows)
  const [wf, setWf] = useState('')
  const [win, setWin] = useState(60)
  const [th, setTh] = useState(DEFAULT_TH)
  const active = wf || workflows.data?.[0] || ''
  const alerts = useFetch(() => (active ? api.monitoring.alerts(active, win, th) : Promise.resolve(null)), [active, win, th])
  const m = alerts.data?.metrics

  const field = (k, step) => (
    <label>{k} <input type="number" step={step} value={th[k]} onChange={(e) => setTh({ ...th, [k]: Number(e.target.value) })} /></label>)

  return (
    <div>
      <Section title="Workflow metrics & alerts" right={<button onClick={() => { workflows.reload(); alerts.reload() }}>↻</button>}>
        <div className="row">
          <label>Workflow <select value={active} onChange={(e) => setWf(e.target.value)}>
            {(workflows.data ?? []).map((w) => <option key={w}>{w}</option>)}</select></label>
          <label>Window (min) <input type="number" value={win} min={1} onChange={(e) => setWin(Number(e.target.value))} /></label>
          {field('max_error_rate', 0.01)}{field('max_p95_ms', 100)}{field('max_avg_cost_usd', 0.01)}
        </div>
        <Err msg={workflows.error || alerts.error} />
        {!active && <p className="muted">No traces ingested yet — add some on the Traces tab.</p>}
        {m && (
          <>
            <div className="kpis">
              <div><b>{m.count}</b><span>traces / {m.window_minutes}m</span></div>
              <div className={m.error_rate > th.max_error_rate ? 'bad' : ''}><b><Pct v={m.error_rate} /></b><span>error rate</span></div>
              <div><b>{m.p50_latency_ms.toFixed(0)}ms</b><span>p50 latency</span></div>
              <div className={m.p95_latency_ms > th.max_p95_ms ? 'bad' : ''}><b>{m.p95_latency_ms.toFixed(0)}ms</b><span>p95 latency</span></div>
              <div><b>${m.total_cost_usd.toFixed(4)}</b><span>total cost</span></div>
              <div className={m.avg_cost_usd > th.max_avg_cost_usd ? 'bad' : ''}><b>${m.avg_cost_usd.toFixed(5)}</b><span>avg cost</span></div>
            </div>
            <h3>Alerts</h3>
            {alerts.data.alerts.length
              ? <ul className="alerts">{alerts.data.alerts.map((a) => <li key={a}>⚠ {a}</li>)}</ul>
              : <p className="ok">All clear — no thresholds breached.</p>}
          </>
        )}
      </Section>
    </div>
  )
}
