import { useState } from 'react'
import { api } from '../api'
import { Code, Err, Form, Id, Section, Status, Table, fmtTime, useFetch } from '../ui'

const BATCH = `[
  {"workflow": "support-bot", "model": "gpt-4o-mini", "latency_ms": 640, "input_tokens": 100, "output_tokens": 30},
  {"workflow": "support-bot", "model": "gpt-4o-mini", "latency_ms": 7200, "input_tokens": 900, "output_tokens": 300},
  {"workflow": "support-bot", "model": "gpt-4o", "latency_ms": 1500, "input_tokens": 2000, "output_tokens": 800, "cost_usd": 0.09},
  {"workflow": "support-bot", "model": "gpt-4o-mini", "latency_ms": 300, "status": "error", "error": "timeout"},
  {"workflow": "summarizer", "model": "gpt-4o", "latency_ms": 2100, "input_tokens": 3000, "output_tokens": 400}
]`

export default function Traces() {
  const [filter, setFilter] = useState({ workflow: '', status: '', limit: 50 })
  const list = useFetch(() => api.traces.list(filter), [filter])
  const workflows = useFetch(api.monitoring.workflows)
  const refresh = () => { list.reload(); workflows.reload() }

  const ingestOne = async (fd) => {
    await api.traces.create({
      workflow: fd.get('workflow'), model: fd.get('model'), latency_ms: Number(fd.get('latency_ms')),
      input: fd.get('input') || null, output: fd.get('output') || null,
      input_tokens: Number(fd.get('input_tokens')) || 0, output_tokens: Number(fd.get('output_tokens')) || 0,
      status: fd.get('status'), error: fd.get('error') || null,
      metadata: fd.get('metadata') ? JSON.parse(fd.get('metadata')) : {},
    })
    refresh()
  }
  const ingestBatch = async (fd) => { await api.traces.batch(JSON.parse(fd.get('batch'))); refresh() }

  return (
    <div className="grid2">
      <Section title="Ingest one trace">
        <Form onSubmit={ingestOne} submitLabel="Ingest">
          <div className="row">
            <label>Workflow <input name="workflow" required defaultValue="support-bot" /></label>
            <label>Model <input name="model" required defaultValue="gpt-4o-mini" /></label>
            <label>Latency ms <input name="latency_ms" type="number" required defaultValue={820} /></label>
          </div>
          <div className="row">
            <label>Input tokens <input name="input_tokens" type="number" defaultValue={120} /></label>
            <label>Output tokens <input name="output_tokens" type="number" defaultValue={40} /></label>
            <label>Status <select name="status"><option>ok</option><option>error</option></select></label>
          </div>
          <label>Input <input name="input" placeholder="How do I reset my password?" /></label>
          <label>Output <input name="output" placeholder="Go to Settings > Security." /></label>
          <label>Error (if status=error) <input name="error" /></label>
          <label>Metadata (JSON) <input name="metadata" defaultValue='{"user_id": "u1"}' /></label>
        </Form>
      </Section>
      <Section title="Ingest batch (JSON array)">
        <Form onSubmit={ingestBatch} submitLabel="Ingest batch">
          <textarea name="batch" rows={9} defaultValue={BATCH} />
        </Form>
      </Section>
      <Section title="Traces" right={
        <div className="row">
          <select value={filter.workflow} onChange={(e) => setFilter({ ...filter, workflow: e.target.value })}>
            <option value="">all workflows</option>{(workflows.data ?? []).map((w) => <option key={w}>{w}</option>)}</select>
          <select value={filter.status} onChange={(e) => setFilter({ ...filter, status: e.target.value })}>
            <option value="">any status</option><option>ok</option><option>error</option></select>
          <button onClick={refresh}>↻</button>
        </div>}>
        <Err msg={list.error} />
        <Table rows={list.data} cols={[
          { h: 'id', r: (t) => <Id v={t.id} /> }, { h: 'workflow', r: (t) => t.workflow }, { h: 'model', r: (t) => t.model },
          { h: 'status', r: (t) => <Status v={t.status} /> }, { h: 'latency', r: (t) => `${t.latency_ms}ms` },
          { h: 'tokens', r: (t) => `${t.input_tokens}/${t.output_tokens}` }, { h: 'cost', r: (t) => `$${t.cost_usd.toFixed(6)}` },
          { h: 'error', r: (t) => t.error ?? '' }, { h: 'meta', r: (t) => Object.keys(t.metadata).length ? <Code v={t.metadata} /> : '' },
          { h: 'time', r: (t) => fmtTime(t.timestamp) }]} />
      </Section>
    </div>
  )
}
