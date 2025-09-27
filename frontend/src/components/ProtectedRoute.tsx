import React from 'react'
import { Navigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function ProtectedRoute({ children, allowedRoles }: { children: React.ReactElement, allowedRoles: Array<'buyer' | 'seller'> }) {
  const { user, loading } = useAuth()
  if (loading) return <div>Loading...</div>
  if (!user) return <Navigate to="/login" />
  if (!allowedRoles.includes(user.role)) return <div>Not authorized</div>
  return children
}
