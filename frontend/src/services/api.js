const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000'
export async function apiRequest(path, options = {}) {
  const token = options.token
  const { token: _token, ...requestOptions } = options
  const response = await fetch(`${API_BASE}${path}`, {
    ...requestOptions,
    headers: {
      ...(requestOptions.body && !(requestOptions.body instanceof FormData) ? {'Content-Type':'application/json'} : {}),
      ...(token ? { Authorization: `Bearer ${token}` } : {}),
      ...(requestOptions.headers || {})
    }
  })
  if (!response.ok) {
    let message = `API request failed: ${response.status}`
    try { const data=await response.json(); message=data.detail || message } catch {}
    throw new Error(message)
  }
  return response.status === 204 ? null : response.json()
}
