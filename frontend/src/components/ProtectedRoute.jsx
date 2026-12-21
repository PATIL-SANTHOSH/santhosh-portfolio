import { Navigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
export default function ProtectedRoute({children}) {
 const auth = useAuth()
 if (!auth || auth.loading) return <div className="min-h-screen grid place-items-center text-slate-400">Checking session…</div>
 return auth.session ? children : <Navigate to="/admin/login" replace />
}
