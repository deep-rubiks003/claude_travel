import { useState } from 'react'
import axios from 'axios'
import type { Itinerary } from '../types'

interface ChatInterfaceProps {
  onSubmitRequest: (response: { session_id: string; itinerary: Itinerary }) => void
}

export default function ChatInterface({ onSubmitRequest }: ChatInterfaceProps) {
  const [message, setMessage] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    if (!message.trim() || isLoading) return

    setIsLoading(true)
    setError(null)

    try {
      const response = await axios.post('http://localhost:8000/api/request', {
        user_id: 'demo-user-123',
        request: message.trim(),
        preferences: {}
      })

      onSubmitRequest(response.data)
    } catch (err) {
      setError('Failed to create itinerary. Please try again.')
      console.error('Error submitting request:', err)
    } finally {
      setIsLoading(false)
    }
  }

  const suggestedQueries = [
    "Plan a 3-day trip to Paris",
    "Weekend getaway to London",
    "5-day adventure in Tokyo",
  ]

  return (
    <div className="max-w-2xl mx-auto">
      {/* Chat Input */}
      <form onSubmit={handleSubmit} className="relative">
        <div className="bg-white rounded-2xl shadow-lg border border-gray-200 overflow-hidden">
          <div className="p-4">
            <textarea
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Tell me where you want to go and what you love..."
              className="w-full resize-none border-0 focus:ring-0 text-gray-900 placeholder-gray-400 text-lg"
              rows={3}
              disabled={isLoading}
            />
          </div>
          <div className="px-4 pb-4 flex items-center justify-between">
            <div className="flex gap-2">
              <button
                type="button"
                onClick={() => setMessage("Plan a 3-day trip to Paris")}
                className="text-xs px-3 py-1.5 bg-primary-50 text-primary-700 rounded-full hover:bg-primary-100 transition"
              >
                Paris
              </button>
              <button
                type="button"
                onClick={() => setMessage("Weekend getaway to London")}
                className="text-xs px-3 py-1.5 bg-accent-50 text-accent-700 rounded-full hover:bg-accent-100 transition"
              >
                London
              </button>
              <button
                type="button"
                onClick={() => setMessage("5-day adventure in Tokyo")}
                className="text-xs px-3 py-1.5 bg-green-50 text-green-700 rounded-full hover:bg-green-100 transition"
              >
                Tokyo
              </button>
            </div>
            <button
              type="submit"
              disabled={!message.trim() || isLoading}
              className="px-6 py-2.5 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl font-medium disabled:opacity-50 disabled:cursor-not-allowed hover:shadow-lg transition-all"
            >
              {isLoading ? (
                <span className="flex items-center gap-2">
                  <svg className="animate-spin h-4 w-4" viewBox="0 0 24 24">
                    <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4" fill="none" />
                    <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z" />
                  </svg>
                  Planning...
                </span>
              ) : (
                'Plan Trip'
              )}
            </button>
          </div>
        </div>
      </form>

      {/* Error Message */}
      {error && (
        <div className="mt-4 p-4 bg-red-50 border border-red-200 rounded-xl text-red-700 text-sm">
          {error}
        </div>
      )}

      {/* How it works */}
      <div className="mt-8 text-center">
        <p className="text-sm text-gray-500 mb-3">Try asking:</p>
        <div className="flex flex-wrap justify-center gap-2">
          {suggestedQueries.map((query) => (
            <button
              key={query}
              onClick={() => setMessage(query)}
              className="px-4 py-2 bg-white border border-gray-200 rounded-full text-sm text-gray-600 hover:border-primary-300 hover:text-primary-600 transition"
            >
              {query}
            </button>
          ))}
        </div>
      </div>
    </div>
  )
}
