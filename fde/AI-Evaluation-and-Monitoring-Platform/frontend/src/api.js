const BASE = '/api/v1'
const KEY_STORAGE = 'evalmon_api_key'

export const getApiKey = () => localStorage.getItem(KEY_STORAGE) || ''
export const setApiKey = (k) => localStorage.setItem(KEY_STORAGE, k)

async function request(method, path, body) {
  const headers = { 'Content-Type': 'application/json' }
  const key = getApiKey()
  if (key) headers['X-API-Key'] = key
  const res = await fetch(BASE + path, { method, headers, body: body === undefined ? undefined : JSON.stringify(body) })
  const data = res.status === 204 ? null : await res.json().catch(() => null)
  if (!res.ok) {
    const detail = data?.detail
    throw new Error(typeof detail === 'string' ? detail : JSON.stringify(detail ?? data) || res.statusText)
  }
  return data
}

const qs = (params) => {
  const p = new URLSearchParams(Object.entries(params).filter(([, v]) => v !== '' && v != null))
  const s = p.toString()
  return s ? `?${s}` : ''
}

export const api = {
  health: () => request('GET', '/health'),
  datasets: {
    list: () => request('GET', '/datasets'),
    get: (id) => request('GET', `/datasets/${id}`),
    create: (body) => request('POST', '/datasets', body),
  },
  prompts: {
    list: () => request('GET', '/prompts'),
    get: (id) => request('GET', `/prompts/${id}`),
    create: (body) => request('POST', '/prompts', body),
  },
  runs: {
    list: (params = {}) => request('GET', `/runs${qs(params)}`),
    get: (id) => request('GET', `/runs/${id}`),
    create: (body) => request('POST', '/runs', body),
    results: (id, failedOnly) => request('GET', `/runs/${id}/results${qs({ failed_only: failedOnly })}`),
    compare: (id, baseline) => request('GET', `/runs/${id}/compare/${baseline}`),
  },
  traces: {
    list: (params = {}) => request('GET', `/traces${qs(params)}`),
    create: (body) => request('POST', '/traces', body),
    batch: (bodies) => request('POST', '/traces/batch', bodies),
  },
  monitoring: {
    workflows: () => request('GET', '/workflows'),
    metrics: (wf, window) => request('GET', `/metrics/${wf}${qs({ window_minutes: window })}`),
    alerts: (wf, window, th) => request('GET', `/alerts/${wf}${qs({ window_minutes: window, ...th })}`),
  },
}
