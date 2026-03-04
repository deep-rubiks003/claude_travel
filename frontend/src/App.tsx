import { useState } from 'react'
import ChatInterface from './components/ChatInterface'
import ItineraryDisplay from './components/ItineraryDisplay'
import BookingStatus from './components/BookingStatus'
import ConfirmationView from './components/ConfirmationView'
import type { Itinerary, Booking } from './types'

type AppState = 'idle' | 'planning' | 'review' | 'booking' | 'confirmed'

function App() {
  const [appState, setAppState] = useState<AppState>('idle')
  const [sessionId, setSessionId] = useState<string>('')
  const [itinerary, setItinerary] = useState<Itinerary | null>(null)
  const [booking, setBooking] = useState<Booking | null>(null)

  const handleRequestSubmitted = (response: { session_id: string, itinerary: Itinerary }) => {
    setSessionId(response.session_id)
    setItinerary(response.itinerary)
    setAppState('review')
  }

  const handleBookingConfirmed = (bookingData: Booking) => {
    setBooking(bookingData)
    setAppState('confirmed')
  }

  const handleNewSearch = () => {
    setAppState('idle')
    setSessionId('')
    setItinerary(null)
    setBooking(null)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-primary-50 via-white to-accent-50">
      {/* Header */}
      <header className="bg-white/80 backdrop-blur-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-6xl mx-auto px-4 py-4 flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="w-10 h-10 bg-gradient-to-br from-primary-500 to-accent-500 rounded-xl flex items-center justify-center">
              <svg className="w-6 h-6 text-white" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3.055 11H5a2 2 0 012 2v1a2 2 0 002 2 2 2 0 012 2v2.945M8 3.935V5.5A2.5 2.5 0 0010.5 8h.5a2 2 0 012 2 2 2 0 104 0 2 2 0 012-2h1.064M15 20.488V18a2 2 0 012-2h3.064M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
              </svg>
            </div>
            <div>
              <h1 className="text-xl font-bold text-gray-900">Drift</h1>
              <p className="text-xs text-gray-500">AI Travel Planner</p>
            </div>
          </div>
          {appState !== 'idle' && (
            <button
              onClick={handleNewSearch}
              className="text-sm text-primary-600 hover:text-primary-700 font-medium"
            >
              New Search
            </button>
          )}
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-6xl mx-auto px-4 py-8">
        {appState === 'idle' && (
          <div className="text-center py-12">
            <div className="mb-8">
              <h2 className="text-4xl font-bold text-gray-900 mb-4">
                Plan your perfect trip with AI
              </h2>
              <p className="text-lg text-gray-600 max-w-2xl mx-auto">
                Just tell us where you want to go and what you love. Our AI agents will create a personalized itinerary and handle all the bookings.
              </p>
            </div>
            <ChatInterface onSubmitRequest={handleRequestSubmitted} />

            {/* Features */}
            <div className="grid md:grid-cols-3 gap-6 mt-16">
              <div className="bg-white rounded-2xl p-6 shadow-sm border border-gray-100">
                <div className="w-12 h-12 bg-primary-100 rounded-xl flex items-center justify-center mb-4">
                  <svg className="w-6 h-6 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2" />
                  </svg>
                </div>
                <h3 className="font-semibold text-gray-900 mb-2">Smart Itineraries</h3>
                <p className="text-sm text-gray-600">Day-by-day plans tailored to your interests and travel style.</p>
              </div>
              <div className="bg-white rounded-2xl p-6 shadow-sm border border-gray-100">
                <div className="w-12 h-12 bg-accent-100 rounded-xl flex items-center justify-center mb-4">
                  <svg className="w-6 h-6 text-accent-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M3 10h18M7 15h1m4 0h1m-7 4h12a3 3 0 003-3V8a3 3 0 00-3-3H6a3 3 0 00-3 3v8a3 3 0 003 3z" />
                  </svg>
                </div>
                <h3 className="font-semibold text-gray-900 mb-2">Instant Booking</h3>
                <p className="text-sm text-gray-600">Flights, hotels, and experiences booked in one seamless flow.</p>
              </div>
              <div className="bg-white rounded-2xl p-6 shadow-sm border border-gray-100">
                <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center mb-4">
                  <svg className="w-6 h-6 text-green-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                    <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 12l2 2 4-4m5.618-4.016A11.955 11.955 0 0112 2.944a11.955 11.955 0 01-8.618 3.04A12.02 12.02 0 003 9c0 5.591 3.824 10.29 9 11.622 5.176-1.332 9-6.03 9-11.622 0-1.042-.133-2.052-.382-3.016z" />
                  </svg>
                </div>
                <h3 className="font-semibold text-gray-900 mb-2">Secure & Trusted</h3>
                <p className="text-sm text-gray-600">Your data is protected with enterprise-grade security.</p>
              </div>
            </div>
          </div>
        )}

        {appState === 'planning' && (
          <div className="text-center py-12">
            <div className="animate-spin w-12 h-12 border-4 border-primary-500 border-t-transparent rounded-full mx-auto mb-4"></div>
            <h2 className="text-2xl font-semibold text-gray-900 mb-2">Creating your itinerary...</h2>
            <p className="text-gray-600">Our AI agents are working on your perfect trip</p>
          </div>
        )}

        {appState === 'review' && itinerary && (
          <ItineraryDisplay
            itinerary={itinerary}
            sessionId={sessionId}
            onBook={() => setAppState('booking')}
          />
        )}

        {appState === 'booking' && itinerary && (
          <BookingStatus
            sessionId={sessionId}
            itinerary={itinerary}
            onConfirmed={handleBookingConfirmed}
          />
        )}

        {appState === 'confirmed' && booking && (
          <ConfirmationView booking={booking} />
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-gray-200 mt-16 py-8">
        <div className="max-w-6xl mx-auto px-4 text-center text-sm text-gray-500">
          <p>&copy; 2026 Drift Travel. Built with multi-agent AI architecture.</p>
        </div>
      </footer>
    </div>
  )
}

export default App
