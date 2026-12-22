import { useEffect, useState } from 'react'
import { Navigate } from 'react-router-dom'
import { apiRequest } from '../services/api'
import { useAuth } from '../context/AuthContext'

export default function ProtectedRoute({ children }) {
  const { session, loading, configured } = useAuth()
  const [checkingAdmin, setCheckingAdmin] = useState(true)
  const [authorized, setAuthorized] = useState(false)
  const [error, setError] = useState('')

  useEffect(() => {
    let active = true
    if (loading) return () => { active = false }
    if (!session || !configured) {
      setCheckingAdmin(false)
      setAuthorized(false)
      return () => { active = false }
    }

    setCheckingAdmin(true)
    apiRequest('/api/admin/me', { token: session.access_token })
      .then(() => {
        if (active) setAuthorized(true)
      })
      .catch((err) => {
        if (active) {
          setAuthorized(false)
          setError(err.message)
        }
      })
      .finally(() => {
        if (active) setCheckingAdmin(false)
      })

    return () => { active = false }
  }, [session?.access_token, loading, configured])

  if (loading || checkingAdmin) return <div className="admin-login"><p className="muted">Verifying administrator access…</p></div>
  if (!session) return <Navigate to="/admin/login" replace />
  if (!authorized) return (
    <div className="admin-login">
      <div className="login-card">
        <span className="eyebrow">ADMIN ACCESS</span>
        <h1>Access unavailable</h1>
        <p className="form-error">{error || 'This account is not authorized to administer the portfolio.'}</p>
        <p>Check the ADMIN_USER_ID setting in the backend environment and sign in with the matching Supabase user.</p>
        <a className="button button-ghost" href="/">Return to portfolio</a>
      </div>
    </div>
  )
  return children
}
