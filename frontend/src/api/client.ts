const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

function getAccessToken(): string | null {
  return localStorage.getItem('accessToken')
}

export async function apiRequest<T = any>(path: string, options: RequestInit = {}): Promise<T> {
  const headers: HeadersInit = {
    'Content-Type': 'application/json',
    ...(options.headers || {})
  }
  const token = getAccessToken()
  if (token) headers['Authorization'] = `Bearer ${token}`

  const res = await fetch(`${API_URL}${path}`, { ...options, headers })
  if (!res.ok) {
    let detail = await res.text()
    try { detail = JSON.parse(detail).detail } catch {}
    throw new Error(detail || res.statusText)
  }
  const contentType = res.headers.get('content-type') || ''
  if (contentType.includes('application/json')) {
    return res.json() as Promise<T>
  }
  // @ts-expect-error allow empty
  return null
}

export const AuthAPI = {
  async login(username: string, password: string) {
    return apiRequest('/api/auth/token/', {
      method: 'POST',
      body: JSON.stringify({ username, password })
    })
  },
  async register(username: string, email: string, password: string, role: 'buyer' | 'seller') {
    return apiRequest('/api/auth/register/', {
      method: 'POST',
      body: JSON.stringify({ username, email, password, role })
    })
  },
  async me() {
    return apiRequest('/api/auth/me/')
  }
}

export const TasksAPI = {
  list() {
    return apiRequest('/api/tasks/')
  },
  get(id: string) {
    return apiRequest(`/api/tasks/${id}/`)
  },
  create(data: { title: string; description: string; deadline?: string }) {
    return apiRequest('/api/tasks/', { method: 'POST', body: JSON.stringify(data) })
  }
}

export const BidsAPI = {
  list(params?: { task?: string }) {
    const q = params?.task ? `?task=${params.task}` : ''
    return apiRequest(`/api/bids/${q}`)
  },
  create(data: { task: number; proposal?: string }) {
    return apiRequest('/api/bids/', { method: 'POST', body: JSON.stringify(data) })
  },
  accept(id: number) {
    return apiRequest(`/api/bids/${id}/accept/`, { method: 'POST' })
  }
}

export const PaymentsAPI = {
  createIntent(task_id: number) {
    return apiRequest('/api/payments/create-intent/', { method: 'POST', body: JSON.stringify({ task_id }) })
  }
}
