import React, { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { BidsAPI, TasksAPI } from '../api/client'
import { useAuth } from '../context/AuthContext'

export default function TaskDetail() {
  const { id } = useParams()
  const { user } = useAuth()
  const navigate = useNavigate()
  const [task, setTask] = useState<any | null>(null)
  const [bids, setBids] = useState<any[]>([])
  const [loading, setLoading] = useState(true)
  const [proposal, setProposal] = useState('')

  useEffect(() => {
    if (!id) return
    Promise.all([
      TasksAPI.get(id),
      user?.role === 'buyer' ? BidsAPI.list({ task: id }) : Promise.resolve([] as any[])
    ]).then(([t, b]) => { setTask(t); setBids(b as any[]) }).finally(() => setLoading(false))
  }, [id, user?.role])

  async function placeBid() {
    if (!id) return
    await BidsAPI.create({ task: Number(id), proposal })
    alert('Bid placed')
  }

  async function acceptBid(bidId: number) {
    await BidsAPI.accept(bidId)
    alert('Bid accepted')
    navigate('/buyer')
  }

  if (loading) return <div>Loading...</div>
  if (!task) return <div>Not found</div>

  return (
    <div>
      <h2>{task.title}</h2>
      <p>{task.description}</p>
      <p>Status: {task.status}</p>

      {user?.role === 'seller' && task.status === 'open' && (
        <div>
          <h3>Place a Bid</h3>
          <textarea placeholder="Proposal (optional)" value={proposal} onChange={e => setProposal(e.target.value)} />
          <div>
            <button onClick={placeBid}>Submit Bid</button>
          </div>
        </div>
      )}

      {user?.role === 'buyer' && (
        <div>
          <h3>Bids</h3>
          {bids.length === 0 && <div>No bids yet.</div>}
          <ul>
            {bids.map(b => (
              <li key={b.id}>
                Seller: {b.seller_username} — Proposal: {b.proposal || '—'} — Status: {b.status}
                {b.status === 'pending' && (
                  <button style={{ marginLeft: 8 }} onClick={() => acceptBid(b.id)}>Accept</button>
                )}
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
