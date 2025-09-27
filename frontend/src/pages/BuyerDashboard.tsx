import React, { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { TasksAPI } from '../api/client'

export default function BuyerDashboard() {
  const [tasks, setTasks] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const navigate = useNavigate()

  useEffect(() => {
    TasksAPI.list().then(setTasks).finally(() => setLoading(false))
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div>
      <h2>My Tasks</h2>
      <div style={{ margin: '0.5rem 0' }}>
        <Link to="/tasks/create">+ Create Task</Link>
      </div>
      <ul>
        {tasks.map(t => (
          <li key={t.id} style={{ marginBottom: 8 }}>
            <Link to={`/tasks/${t.id}`}>{t.title}</Link>
            <span style={{ marginLeft: 8 }}>[{t.status}]</span>
            {t.status === 'assigned' && (
              <button style={{ marginLeft: 12 }} onClick={() => navigate(`/pay/${t.id}`)}>Pay $10</button>
            )}
          </li>
        ))}
      </ul>
    </div>
  )
}
