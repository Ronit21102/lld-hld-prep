import { useEffect, useState } from 'react'
import { api } from '../api'
import { Code, Err, Form, Id, Pct, Section, Status, Table, fmtTime, useFetch } from '../ui'

const Summary = ({ s }) => (
  <div className="kpis">
    <div><b>{s.passed}/{s.total}</b><span>passed</span></div>
    <div><b><Pct v={s.pass_rate} /></b><span>pass rate</span></div>
    <div><b>{s.mean_score.toFixed(2)}</b><span>mean score</span></div>
    <div><b>{s.p95_latency_ms.toFixed(0)}ms</b><span>p95 latency</span></div>
    <div><b>${s.total_cost_usd.toFixed(5)}</b><span>cost</span></div>
    <div><b>{s.errors}</b><span>errors</span></div>
  </div>
)

function RunDetail({ runId, allRuns, onClose }) {
  const [run, setRun] = useState(null)
  const [failedOnly, setFailedOnly] = useState(false)
  const [baseline, setBaseline] = useState('')
  const [cmp, setCmp] = useState(null)
  const [err, setErr] = useState(null)
  const results = useFetch(() => api.runs.results(runId, failedOnly), [runId, failedOnly])

  // Poll while the run is pending/running (background runs).
  useEffect(() => {
    let timer
    const tick = () => api.runs.get(runId).then((r) => {
      setRun(r)
      if (r.status === 'pending' || r.status === 'running') timer = setTimeout(tick, 1000)
      else results.reload()
    }).catch((e) => setErr(e.message))
    tick()
    return () => clearTimeout(timer)
  }, [runId]) // eslint-disable-line react-hooks/exhaustive-deps

  const compare = () => api.runs.compare(runId, baseline).then(setCmp).catch((e) => setErr(e.message))

  if (!run) return <Section title="Run"><Err msg={err} /><p className="muted">Loading…</p></Section>
  return (
    <Section title={<>Run <Id v={run.id} /> <Status v={run.status} /></>} right={<button onClick={onClose}>×</button>}>
      <p className="muted">dataset <Id v={run.dataset_id} /> · prompt <Id v={run.prompt_id} /> · model {run.model} · finished {fmtTime(run.finished_at)}</p>
      <Summary s={run.summary} />
      <Err msg={err} />

      <h3>Compare against baseline</h3>
      <div className="row">
        <select value={baseline} onChange={(e) => setBaseline(e.target.value)}>
          <option value="">pick a baseline run…</option>
          {allRuns.filter((r) => r.id !== runId && r.status === 'completed').map((r) => (
            <option key={r.id} value={r.id}>{r.id} · {r.model} · {(r.summary.pass_rate * 100).toFixed(0)}% · {fmtTime(r.created_at)}</option>))}
        </select>
        <button disabled={!baseline} onClick={compare}>Compare</button>
      </div>
      {cmp && (
        <div className={`cmp ${cmp.regressed ? 'bad' : 'good'}`}>
          <b>{cmp.regressed ? 'REGRESSED' : 'No regression'}</b>
          <span>pass rate Δ {(cmp.pass_rate_delta * 100).toFixed(1)}pp</span>
          <span>score Δ {cmp.mean_score_delta.toFixed(3)}</span>
          <span>p95 Δ {cmp.p95_latency_delta_ms.toFixed(0)}ms</span>
          <span>cost Δ ${cmp.cost_delta_usd.toFixed(6)}</span>
        </div>
      )}

      <h3>Results <label className="inline"><input type="checkbox" checked={failedOnly} onChange={(e) => setFailedOnly(e.target.checked)} /> failed only</label></h3>
      <Err msg={results.error} />
      <Table rows={results.data} cols={[
        { h: 'example', r: (r) => <Id v={r.example_id} /> },
        { h: 'input', r: (r) => <Code v={Object.keys(r.input ?? {}).length === 1 ? Object.values(r.input)[0] : r.input} /> },
        { h: 'expected', r: (r) => r.expected ?? '—' },
        { h: 'passed', r: (r) => <Status v={r.passed ? 'pass' : 'fail'} /> },
        { h: 'score', r: (r) => r.score.toFixed(2) },
        { h: 'output', r: (r) => <Code v={r.error ? `ERROR: ${r.error}` : r.output} /> },
        { h: 'checks', r: (r) => r.checks.map((c) => `${c.type}:${c.passed ? '✓' : '✗'}${c.detail ? ` (${c.detail})` : ''}`).join('\n') || '—' },
        { h: 'latency', r: (r) => `${r.latency_ms.toFixed(0)}ms` },
        { h: 'cost', r: (r) => `$${r.cost_usd.toFixed(6)}` }]} />
    </Section>
  )
}

export default function Runs() {
  const datasets = useFetch(api.datasets.list)
  const prompts = useFetch(api.prompts.list)
  const runs = useFetch(() => api.runs.list({ limit: 50 }))
  const [selected, setSelected] = useState(null)

  const names = (rows) => [...new Set((rows ?? []).map((r) => r.name))]
  const create = async (fd) => {
    const run = await api.runs.create({
      dataset_id: fd.get('dataset_id'), prompt_id: fd.get('prompt_id'),
      model: fd.get('model') || null, concurrency: Number(fd.get('concurrency')) || null,
      background: fd.get('background') === 'on',
    })
    runs.reload(); setSelected(run.id)
  }

  return (
    <div className="grid2">
      <Section title="Start a run">
        <Form onSubmit={create} submitLabel="Run evaluation">
          <label>Dataset (name → latest version)
            <select name="dataset_id" required>{names(datasets.data).map((n) => <option key={n}>{n}</option>)}</select></label>
          <label>Prompt (name → latest version)
            <select name="prompt_id" required>{names(prompts.data).map((n) => <option key={n}>{n}</option>)}</select></label>
          <label>Model (blank = server default) <input name="model" placeholder="gpt-4o-mini" /></label>
          <label>Concurrency <input name="concurrency" type="number" min={1} max={32} defaultValue={4} /></label>
          <label className="inline"><input name="background" type="checkbox" /> run in background (poll for status)</label>
        </Form>
      </Section>
      <Section title="Runs" right={<button onClick={runs.reload}>↻</button>}>
        <Err msg={runs.error} />
        <Table rows={runs.data} onRow={(r) => setSelected(r.id)} cols={[
          { h: 'id', r: (r) => <Id v={r.id} /> }, { h: 'status', r: (r) => <Status v={r.status} /> },
          { h: 'model', r: (r) => r.model }, { h: 'pass', r: (r) => `${r.summary.passed}/${r.summary.total}` },
          { h: 'rate', r: (r) => <Pct v={r.summary.pass_rate} /> }, { h: 'errors', r: (r) => r.summary.errors },
          { h: 'created', r: (r) => fmtTime(r.created_at) }]} />
      </Section>
      {selected && <RunDetail key={selected} runId={selected} allRuns={runs.data ?? []} onClose={() => setSelected(null)} />}
    </div>
  )
}
