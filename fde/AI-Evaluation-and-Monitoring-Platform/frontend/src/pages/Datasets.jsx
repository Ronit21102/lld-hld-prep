import { useState } from 'react'
import { api } from '../api'
import { Code, Err, Form, Id, Section, Table, fmtTime, useFetch } from '../ui'

const SAMPLE = `{"input": {"q": "Paris"}, "expected": "Paris", "checks": [{"type": "contains"}]}
{"input": {"q": "4"}, "expected": "4", "checks": [{"type": "exact_match"}]}
{"input": {"q": "{\\"name\\": \\"Ada\\"}"}, "checks": [{"type": "json_valid"}]}
{"input": {"q": "Shakespeare wrote Hamlet"}, "expected": "Shakespeare"}`

const parseJsonl = (text) => text.split('\n').map((l) => l.trim()).filter(Boolean).map((l) => JSON.parse(l))

export default function Datasets() {
  const list = useFetch(api.datasets.list)
  const [selected, setSelected] = useState(null)
  const [selErr, setSelErr] = useState(null)

  const open = (row) => api.datasets.get(row.id).then(setSelected).catch((e) => setSelErr(e.message))
  const create = async (fd) => {
    await api.datasets.create({ name: fd.get('name'), examples: parseJsonl(fd.get('examples')) })
    list.reload()
  }

  return (
    <div className="grid2">
      <Section title="Create dataset">
        <Form onSubmit={create}>
          <label>Name <input name="name" required placeholder="echo" /></label>
          <label>Examples (JSONL, one per line; checks: exact_match | contains | json_valid | llm_judge)
            <textarea name="examples" rows={8} required defaultValue={SAMPLE} />
          </label>
        </Form>
      </Section>
      <Section title="Datasets" right={<button onClick={list.reload}>↻</button>}>
        <Err msg={list.error} />
        <Table rows={list.data} onRow={open} cols={[
          { h: 'id', r: (d) => <Id v={d.id} /> }, { h: 'name', r: (d) => d.name },
          { h: 'v', r: (d) => d.version }, { h: 'created', r: (d) => fmtTime(d.created_at) }]} />
      </Section>
      {(selected || selErr) && (
        <Section title={`Dataset ${selected?.name ?? ''} v${selected?.version ?? ''}`} right={<button onClick={() => setSelected(null)}>×</button>}>
          <Err msg={selErr} />
          {selected && <Table rows={selected.examples} cols={[
            { h: 'id', r: (e) => <Id v={e.id} /> }, { h: 'input', r: (e) => <Code v={e.input} /> },
            { h: 'expected', r: (e) => e.expected ?? '—' },
            { h: 'checks', r: (e) => e.checks.map((c) => c.type + (c.value ? `(${c.value})` : '')).join(', ') || 'default' }]} />}
        </Section>
      )}
    </div>
  )
}
