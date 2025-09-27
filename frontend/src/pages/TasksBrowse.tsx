import React, { useEffect, useState } from 'react'
import { TasksAPI, BidsAPI } from '../api/client'

export default function TasksBrowse() {
  const [tasks, setTasks] = useState<any[]>([])
  const [proposal, setProposal] = useState<string>('')
  const [selectedTask, setSelectedTask] = useState<number | null>(null)

  useEffect(() => {
    TasksAPI.list().then(setTasks)
  }, [])

  async function placeBid(taskId: number) {
    await BidsAPI.create({ task: taskId, proposal })
    alert('Bid placed')
    setProposal('')
    setSelectedTask(null)
  }

  return (
    <div>
      <h2>Open Tasks</h2>
      <ul>
        {tasks.map(t => (
          <li key={t.id} style={{ marginBottom: 8 }}>
            <div>
              <strong>{t.title}</strong> — {t.description}
            </div>
            <div>
              {selectedTask === t.id ? (
                <>
                  <input placeholder="Proposal (optional)" value={proposal} onChange={e => setProposal(e.target.value)} />
                  <button onClick={() => placeBid(t.id)}>Submit Bid</button>
                  <button onClick={() => setSelectedTask(null)}>Cancel</button>
                </>
              ) : (
                <button onClick={() => setSelectedTask(t.id)}>Place Bid</button>
              )}
            </div>
          </li>
        ))}
      </ul>
    </div>
  )
}
