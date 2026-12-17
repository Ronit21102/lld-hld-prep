import { useState } from 'react'
import { api, getApiKey, setApiKey } from './api'
import { useFetch } from './ui'
import Datasets from './pages/Datasets'
import Prompts from './pages/Prompts'
import Runs from './pages/Runs'
import Traces from './pages/Traces'
import Monitoring from './pages/Monitoring'

const TABS = { Datasets, Prompts, Runs, Traces, Monitoring }

export default function App() {
  const [tab, setTab] = useState('Runs')
  const [key, setKey] = useState(getApiKey())
  const health = useFetch(api.health)
  const Page = TABS[tab]

  const saveKey = (k) => { setKey(k); setApiKey(k) }

  return (
    <>
      <nav>
        <h1>evalmon</h1>
        {Object.keys(TABS).map((t) => <button key={t} className={t === tab ? 'active' : ''} onClick={() => setTab(t)}>{t}</button>)}
        <span className="spacer" />
        <input className="key" type="password" placeholder="X-API-Key (if server requires it)" value={key} onChange={(e) => saveKey(e.target.value)} />
        <span className={`dot ${health.data?.ok ? 'up' : 'down'}`} title={health.error || 'API reachable'} />
      </nav>
      <main key={key}><Page /></main>
    </>
  )
}
