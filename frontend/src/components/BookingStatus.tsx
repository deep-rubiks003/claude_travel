import { useState, useEffect } from 'react'
import axios from 'axios'
import type { Itinerary, Booking } from '../types'

interface BookingStatusProps {
  sessionId: string
  itinerary: Itinerary
  onConfirmed: (booking: Booking) => void
}

type BookingStep = 'payment' | 'processing' | 'flights' | 'hotels' | 'confirmation'

export default function BookingStatus({ sessionId, itinerary, onConfirmed }: BookingStatusProps) {
  const [currentStep, setCurrentStep] = useState<BookingStep>('payment')
  const [isProcessing, setIsProcessing] = useState(false)
  const [paymentData, setPaymentData] = useState({
    cardNumber: '',
    expiry: '',
    cvv: '',
    cardholder: ''
  })
  const [error, setError] = useState<string | null>(null)

  const steps: { key: BookingStep; label: string; icon: JSX.Element }[] = [
    {
      key: 'payment',
      label: 'Payment',
      icon: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z" />
        </svg>
      )
    },
    {
      key: 'processing',
      label: 'Processing',
      icon: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M4 4v5h.582m15.356 2A8.001 8.001 0 004.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 01-15.357-2m15.357 2H15" />
        </svg>
      )
    },
    {
      key: 'flights',
      label: 'Flights',
      icon: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
        </svg>
      )
    },
    {
      key: 'hotels',
      label: 'Hotels',
      icon: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
        </svg>
      )
    },
    {
      key: 'confirmation',
      label: 'Confirmation',
      icon: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z" />
        </svg>
      )
    }
  ]

  const handlePaymentSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setIsProcessing(true)
    setError(null)
    setCurrentStep('processing')

    // Simulate processing delay
    await new Promise(resolve => setTimeout(resolve, 1500))
    setCurrentStep('flights')

    // Simulate flight booking
    await new Promise(resolve => setTimeout(resolve, 1500))
    setCurrentStep('hotels')

    // Simulate hotel booking
    await new Promise(resolve => setTimeout(resolve, 1500))

    try {
      const response = await axios.post('http://localhost:8000/api/book', {
        session_id: sessionId,
        user_id: 'demo-user-123'
      })

      setCurrentStep('confirmation')
      onConfirmed(response.data)
    } catch (err) {
      setError('Booking failed. Please try again.')
    } finally {
      setIsProcessing(false)
    }
  }

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const { name, value } = e.target
    setPaymentData(prev => ({ ...prev, [name]: value }))
  }

  const formatCardNumber = (value: string) => {
    const v = value.replace(/\s+/g, '').replace(/[^0-9]/gi, '')
    const matches = v.match(/\d{4,16}/g)
    const match = (matches && matches[0]) || ''
    const parts = []
    for (let i = 0, len = match.length; i < len; i += 4) {
      parts.push(match.substring(i, i + 4))
    }
    return parts.length ? parts.join(' ') : value
  }

  return (
    <div className="max-w-2xl mx-auto">
      {/* Progress Steps */}
      <div className="bg-white rounded-2xl shadow-sm border border-gray-200 p-6 mb-6">
        <div className="flex items-center justify-between">
          {steps.map((step, index) => {
            const isCompleted = steps.findIndex(s => s.key === currentStep) > index
            const isCurrent = step.key === currentStep

            return (
              <div key={step.key} className="flex items-center">
                <div
                  className={`w-10 h-10 rounded-full flex items-center justify-center transition-all ${
                    isCompleted
                      ? 'bg-green-500 text-white'
                      : isCurrent
                      ? 'bg-primary-500 text-white ring-4 ring-primary-200'
                      : 'bg-gray-200 text-gray-400'
                  }`}
                >
                  {isCompleted ? (
                    <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                      <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
                    </svg>
                  ) : (
                    step.icon
                  )}
                </div>
                <div className="ml-2 text-sm font-medium text-gray-700 hidden sm:block">
                  {step.label}
                </div>
                {index < steps.length - 1 && (
                  <div
                    className={`w-8 sm:w-16 h-0.5 mx-2 ${
                      isCompleted ? 'bg-green-500' : 'bg-gray-200'
                    }`}
                  />
                )}
              </div>
            )
          })}
        </div>
      </div>

      {/* Payment Form */}
      {currentStep === 'payment' && (
        <div className="bg-white rounded-2xl shadow-sm border border-gray-200 p-6 animate-fade-in">
          <h3 className="text-xl font-semibold text-gray-900 mb-6">Payment Details</h3>

          <div className="bg-gradient-to-br from-primary-500 to-accent-500 rounded-xl p-4 mb-6 text-white">
            <div className="flex justify-between items-center mb-4">
              <span className="text-sm opacity-80">Total Amount</span>
              <span className="text-2xl font-bold">${itinerary.total_estimated_cost.toLocaleString()}</span>
            </div>
            <div className="text-sm opacity-80">
              {itinerary.destination} • {itinerary.duration_days} days • {itinerary.travelers} traveler{itinerary.travelers > 1 ? 's' : ''}
            </div>
          </div>

          <form onSubmit={handlePaymentSubmit} className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Card Number
              </label>
              <input
                type="text"
                name="cardNumber"
                value={paymentData.cardNumber}
                onChange={(e) => setPaymentData(prev => ({ ...prev, cardNumber: formatCardNumber(e.target.value) }))}
                placeholder="1234 5678 9012 3456"
                className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                maxLength={19}
                required
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Cardholder Name
              </label>
              <input
                type="text"
                name="cardholder"
                value={paymentData.cardholder}
                onChange={handleInputChange}
                placeholder="John Doe"
                className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                required
              />
            </div>

            <div className="grid grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Expiry Date
                </label>
                <input
                  type="text"
                  name="expiry"
                  value={paymentData.expiry}
                  onChange={handleInputChange}
                  placeholder="MM/YY"
                  className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                  maxLength={5}
                  required
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  CVV
                </label>
                <input
                  type="text"
                  name="cvv"
                  value={paymentData.cvv}
                  onChange={handleInputChange}
                  placeholder="123"
                  className="w-full px-4 py-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-transparent"
                  maxLength={4}
                  required
                />
              </div>
            </div>

            {error && (
              <div className="p-4 bg-red-50 border border-red-200 rounded-xl text-red-700 text-sm">
                {error}
              </div>
            )}

            <button
              type="submit"
              disabled={isProcessing}
              className="w-full py-4 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl font-semibold text-lg hover:shadow-lg transition-all disabled:opacity-50"
            >
              Pay ${itinerary.total_estimated_cost.toLocaleString()}
            </button>

            <p className="text-xs text-gray-500 text-center">
              <svg className="inline w-4 h-4 mr-1" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 15v2m-6 4h12a2 2 0 002-2v-6a2 2 0 00-2-2H6a2 2 0 00-2 2v6a2 2 0 002 2zm10-10V7a4 4 0 00-8 0v4h8z" />
              </svg>
              Secure payment powered by Drift
            </p>
          </form>
        </div>
      )}

      {/* Processing State */}
      {(currentStep === 'processing' || currentStep === 'flights' || currentStep === 'hotels') && (
        <div className="bg-white rounded-2xl shadow-sm border border-gray-200 p-8 text-center animate-fade-in">
          <div className="w-16 h-16 border-4 border-primary-500 border-t-transparent rounded-full animate-spin mx-auto mb-4"></div>
          <h3 className="text-xl font-semibold text-gray-900 mb-2">
            {currentStep === 'processing' && 'Processing your payment...'}
            {currentStep === 'flights' && 'Booking your flights...'}
            {currentStep === 'hotels' && 'Reserving your hotels...'}
          </h3>
          <p className="text-gray-600">Please wait while we confirm your booking</p>

          <div className="mt-6 space-y-2">
            <div className={`flex items-center justify-center gap-2 ${currentStep === 'processing' ? 'text-primary-600' : 'text-green-600'}`}>
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M5 13l4 4L19 7" />
              </svg>
              <span>Payment verified</span>
            </div>
            <div className={`flex items-center justify-center gap-2 ${currentStep === 'flights' ? 'text-primary-600' : currentStep === 'processing' ? 'text-gray-400' : 'text-green-600'}`}>
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
              </svg>
              <span>Flight booking {currentStep === 'flights' ? 'in progress...' : currentStep === 'processing' ? 'pending...' : 'confirmed'}</span>
            </div>
            <div className={`flex items-center justify-center gap-2 ${currentStep === 'hotels' ? 'text-primary-600' : currentStep === 'flights' || currentStep === 'processing' ? 'text-gray-400' : 'text-green-600'}`}>
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
              </svg>
              <span>Hotel reservation {currentStep === 'hotels' ? 'in progress...' : currentStep === 'flights' || currentStep === 'processing' ? 'pending...' : 'confirmed'}</span>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
