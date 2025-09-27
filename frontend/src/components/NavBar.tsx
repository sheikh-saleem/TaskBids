import React from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'

export default function NavBar() {
  const { user, logout } = useAuth()
  const navigate = useNavigate()

  return (
    <nav style={{ display: 'flex', gap: 12, padding: '0.75rem 1rem', borderBottom: '1px solid #e5e7eb' }}>
      <Link to="/">TaskBid</Link>
      {user?.role === 'buyer' && (
        <>
          <Link to="/buyer">My Tasks</Link>
          <Link to="/tasks/create">Create Task</Link>
        </>
      )}
      {user?.role === 'seller' && (
        <>
          <Link to="/seller">My Bids</Link>
          <Link to="/tasks/browse">Browse Tasks</Link>
        </>
      )}
      <div style={{ marginLeft: 'auto' }}>
        {user ? (
          <>
            <span style={{ marginRight: 8 }}>Hi, {user.username} ({user.role})</span>
            <button onClick={() => { logout(); navigate('/login') }}>Logout</button>
          </>
        ) : (
          <>
            <Link to="/login">Login</Link>
            <span> | </span>
            <Link to="/register">Register</Link>
          </>
        )}
      </div>
    </nav>
  )
}
