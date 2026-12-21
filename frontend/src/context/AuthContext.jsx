import { createContext,useContext,useEffect,useState } from 'react'
import { supabase } from '../lib/supabase'
const AuthContext = createContext(null)
export function AuthProvider({children}) {
 const [session,setSession] = useState(null)
 const [loading,setLoading] = useState(Boolean(supabase))
 useEffect(() => {
  if (!supabase) { setLoading(false); return }
  supabase.auth.getSession().then(({data,error}) => { if(!error) setSession(data.session); setLoading(false) })
  const {data:listener} = supabase.auth.onAuthStateChange((_event,next) => setSession(next))
  return () => listener.subscription.unsubscribe()
 },[])
 const signIn = async (email,password) => {
  if(!supabase) throw new Error('Supabase is not configured yet.')
  const {data,error}=await supabase.auth.signInWithPassword({email,password})
  if(error) throw error
  setSession(data.session)
 }
 const signOut = async () => { if(supabase) await supabase.auth.signOut(); setSession(null) }
 return <AuthContext.Provider value={{session,loading,signIn,signOut,configured:Boolean(supabase)}}>{children}</AuthContext.Provider>
}
export const useAuth = () => useContext(AuthContext)
