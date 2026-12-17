import { useState } from 'react'
import { api } from '../api'
import { Code, Err, Form, Id, Section, Table, fmtTime, useFetch } from '../ui'

export default function Prompts() {
  const list = useFetch(api.prompts.list)
  const [selected, setSelected] = useState(null)

  const create = async (fd) => {
    await api.prompts.create({ name: fd.get('name'), template: fd.get('template'), system: fd.get('system') || null })
    list.reload()
  }

  return (
    <div className="grid2">
      <Section title="Create prompt">
        <Form onSubmit={create}>
          <label>Name (same name again = new version) <input name="name" required placeholder="echo-prompt" /></label>
          <label>System (optional) <input name="system" placeholder="You are concise." /></label>
          <label>Template (str.format with example input keys) <textarea name="template" rows={3} required defaultValue="{q}" /></label>
        </Form>
      </Section>
      <Section title="Prompts" right={<button onClick={list.reload}>↻</button>}>
        <Err msg={list.error} />
        <Table rows={list.data} onRow={(r) => api.prompts.get(r.id).then(setSelected)} cols={[
          { h: 'id', r: (p) => <Id v={p.id} /> }, { h: 'name', r: (p) => p.name },
          { h: 'v', r: (p) => p.version }, { h: 'created', r: (p) => fmtTime(p.created_at) }]} />
      </Section>
      {selected && (
        <Section title={`Prompt ${selected.name} v${selected.version}`} right={<button onClick={() => setSelected(null)}>×</button>}>
          <Code v={selected} />
        </Section>
      )}
    </div>
  )
}
