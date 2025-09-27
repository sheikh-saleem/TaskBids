import React, { createContext, useContext, useEffect, useState } from 'react'
import { AuthAPI } from '../api/client'

type Role = 'buyer' | 'seller'

export interface User {
  id: number
  username: string
  email: string
  role: Role
}

interface AuthContextType {
  user: User | null
  loading: boolean
  login: (username: string, password: string) => Promise<User>
  register: (username: string, email: string, password: string, role: Role) => Promise<User>
  logout: () => void
}

const AuthContext = createContext<AuthContextType | undefined>(undefined)

export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [user, setUser] = useState<User | null>(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const token = localStorage.getItem('accessToken')
    if (!token) { setLoading(false); return }
    AuthAPI.me().then((u) => setUser(u)).catch(() => {
      localStorage.removeItem('accessToken')
      localStorage.removeItem('refreshToken')
    }).finally(() => setLoading(false))
  }, [])

  async function login(username: string, password: string) {
    const data = await AuthAPI.login(username, password)
    localStorage.setItem('accessToken', data.access)
    localStorage.setItem('refreshToken', data.refresh)
    setUser(data.user)
    return data.user as User
  }

  async function register(username: string, email: string, password: string, role: Role) {
    await AuthAPI.register(username, email, password, role)
    const u = await login(username, password)
    return u
  }

  function logout() {
    localStorage.removeItem('accessToken')
    localStorage.removeItem('refreshToken')
    setUser(null)
  }

  return (
    <AuthContext.Provider value={{ user, loading, login, register, logout }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const ctx = useContext(AuthContext)
  if (!ctx) throw new Error('useAuth must be used within AuthProvider')
  return ctx
}
