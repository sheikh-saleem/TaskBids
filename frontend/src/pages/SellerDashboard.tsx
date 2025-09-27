import React, { useEffect, useState } from 'react'
import { BidsAPI } from '../api/client'

export default function SellerDashboard() {
  const [bids, setBids] = useState<any[]>([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    BidsAPI.list().then(setBids).finally(() => setLoading(false))
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div>
      <h2>My Bids</h2>
      <ul>
        {bids.map(b => (
          <li key={b.id}>
            Task #{b.task} — Proposal: {b.proposal || '—'} — Status: {b.status}
          </li>
        ))}
      </ul>
    </div>
  )
}
