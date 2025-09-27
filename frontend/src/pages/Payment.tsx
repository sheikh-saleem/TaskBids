import React, { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Elements, PaymentElement, useStripe, useElements } from '@stripe/react-stripe-js'
import { loadStripe } from '@stripe/stripe-js'
import { PaymentsAPI } from '../api/client'

const stripePromise = loadStripe(import.meta.env.VITE_STRIPE_PK)

function CheckoutForm({ taskId }: { taskId: number }) {
  const stripe = useStripe()
  const elements = useElements()
  const navigate = useNavigate()
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault()
    if (!stripe || !elements) return
    setLoading(true)
    setError(null)

    const { error } = await stripe.confirmPayment({
      elements,
      confirmParams: {
        return_url: window.location.origin + '/buyer'
      },
      redirect: 'if_required'
    })
    if (error) setError(error.message || 'Payment failed')
    else navigate('/buyer')
    setLoading(false)
  }

  return (
    <form onSubmit={handleSubmit}>
      <PaymentElement />
      {error && <div style={{ color: 'red', marginTop: 8 }}>{error}</div>}
      <button disabled={loading || !stripe || !elements} style={{ marginTop: 12 }}>
        {loading ? 'Processing...' : 'Pay $10'}
      </button>
    </form>
  )
}

export default function Payment() {
  const { taskId } = useParams()
  const [clientSecret, setClientSecret] = useState<string | null>(null)

  useEffect(() => {
    if (!taskId) return
    PaymentsAPI.createIntent(Number(taskId)).then(({ client_secret }) => setClientSecret(client_secret))
  }, [taskId])

  if (!clientSecret) return <div>Loading payment...</div>

  return (
    <Elements stripe={stripePromise} options={{ clientSecret }}>
      <h2>Pay $10 for Task #{taskId}</h2>
      <CheckoutForm taskId={Number(taskId)} />
    </Elements>
  )
}
