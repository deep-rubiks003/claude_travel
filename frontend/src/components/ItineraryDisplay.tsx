import type { Itinerary } from '../types'

interface ItineraryDisplayProps {
  itinerary: Itinerary
  sessionId: string
  onBook: () => void
}

export default function ItineraryDisplay({ itinerary, onBook }: ItineraryDisplayProps) {
  const getActivityIcon = (type: string) => {
    const icons: Record<string, JSX.Element> = {
      sightseeing: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
        </svg>
      ),
      dining: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
        </svg>
      ),
      transport: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 7h12m0 0l-4-4m4 4l-4 4m0 6H4m0 0l4 4m-4-4l4-4" />
        </svg>
      ),
      activity: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M14.752 11.168l-3.197-2.132A1 1 0 0010 9.87v4.263a1 1 0 001.555.832l3.197-2.132a1 1 0 000-1.664z" />
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M21 12a9 9 0 11-18 0 9 9 0 0118 0z" />
        </svg>
      ),
      free_time: (
        <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 8v4l3 3m6-3a9 9 0 11-18 0 9 9 0 0118 0z" />
        </svg>
      ),
    }
    return icons[type] || icons.sightseeing
  }

  const getActivityColor = (type: string) => {
    const colors: Record<string, string> = {
      sightseeing: 'bg-blue-100 text-blue-700',
      dining: 'bg-orange-100 text-orange-700',
      transport: 'bg-purple-100 text-purple-700',
      activity: 'bg-pink-100 text-pink-700',
      free_time: 'bg-green-100 text-green-700',
    }
    return colors[type] || 'bg-gray-100 text-gray-700'
  }

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="bg-white rounded-2xl shadow-sm border border-gray-200 p-6">
        <div className="flex items-start justify-between">
          <div>
            <h2 className="text-3xl font-bold text-gray-900 mb-2">{itinerary.destination}</h2>
            <p className="text-gray-600">
              {itinerary.duration_days} days • {itinerary.travelers} traveler{itinerary.travelers > 1 ? 's' : ''}
            </p>
          </div>
          <div className="text-right">
            <div className="text-sm text-gray-500 mb-1">Estimated Total</div>
            <div className="text-3xl font-bold text-primary-600">
              ${itinerary.total_estimated_cost.toLocaleString()}
            </div>
          </div>
        </div>
      </div>

      {/* Flights */}
      {itinerary.flights.length > 0 && (
        <div className="bg-white rounded-2xl shadow-sm border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <svg className="w-5 h-5 text-primary-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M12 19l9 2-9-18-9 18 9-2zm0 0v-8" />
            </svg>
            Flights
          </h3>
          <div className="space-y-3">
            {itinerary.flights.map((flight, idx) => (
              <div key={idx} className="border border-gray-200 rounded-xl p-4">
                <div className="flex items-center justify-between">
                  <div>
                    <div className="font-medium text-gray-900">{flight.airline}</div>
                    <div className="text-sm text-gray-500">{flight.flight_number}</div>
                  </div>
                  <div className="text-right">
                    <div className="font-medium text-gray-900">
                      {flight.departure_airport} → {flight.arrival_airport}
                    </div>
                    <div className="text-sm text-gray-500">{flight.duration}</div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Hotels */}
      {itinerary.hotels.length > 0 && (
        <div className="bg-white rounded-2xl shadow-sm border border-gray-200 p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4 flex items-center gap-2">
            <svg className="w-5 h-5 text-accent-600" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M19 21V5a2 2 0 00-2-2H7a2 2 0 00-2 2v16m14 0h2m-2 0h-5m-9 0H3m2 0h5M9 7h1m-1 4h1m4-4h1m-1 4h1m-5 10v-5a1 1 0 011-1h2a1 1 0 011 1v5m-4 0h4" />
            </svg>
            Hotels
          </h3>
          <div className="space-y-3">
            {itinerary.hotels.map((hotel, idx) => (
              <div key={idx} className="border border-gray-200 rounded-xl p-4">
                <div className="flex items-center justify-between">
                  <div>
                    <div className="font-medium text-gray-900">{hotel.name}</div>
                    <div className="text-sm text-gray-500">{hotel.room_type}</div>
                  </div>
                  <div className="text-right">
                    <div className="font-medium text-gray-900">${hotel.total_price}</div>
                    <div className="text-sm text-gray-500">{hotel.rating}★</div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Day-by-Day Itinerary */}
      <div className="bg-white rounded-2xl shadow-sm border border-gray-200 p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">Your Itinerary</h3>
        <div className="space-y-6">
          {itinerary.days.map((day) => (
            <div key={day.day_number} className="relative">
              {day.day_number !== itinerary.days[0].day_number && (
                <div className="absolute -top-3 left-6 right-0 border-t border-dashed border-gray-300" />
              )}
              <div className="flex gap-4">
                <div className="flex-shrink-0 w-12 h-12 bg-primary-100 rounded-full flex items-center justify-center font-semibold text-primary-700">
                  {day.day_number}
                </div>
                <div className="flex-1">
                  <h4 className="font-semibold text-gray-900 mb-2">{day.theme}</h4>
                  <div className="space-y-2">
                    {day.activities.map((activity, actIdx) => (
                      <div
                        key={actIdx}
                        className="flex items-start gap-3 p-3 bg-gray-50 rounded-lg"
                      >
                        <div className={`w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0 ${getActivityColor(activity.type)}`}>
                          {getActivityIcon(activity.type)}
                        </div>
                        <div className="flex-1 min-w-0">
                          <div className="font-medium text-gray-900">{activity.title}</div>
                          <div className="text-sm text-gray-600">{activity.description}</div>
                          {activity.start_time && (
                            <div className="text-xs text-gray-500 mt-1">
                              {activity.start_time}
                              {activity.end_time && ` - ${activity.end_time}`}
                            </div>
                          )}
                        </div>
                        {activity.cost && (
                          <div className="text-sm font-medium text-gray-900">
                            ${activity.cost}
                          </div>
                        )}
                      </div>
                    ))}
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Book Button */}
      <div className="flex justify-end">
        <button
          onClick={onBook}
          className="px-8 py-3 bg-gradient-to-r from-primary-500 to-accent-500 text-white rounded-xl font-semibold text-lg hover:shadow-lg transition-all"
        >
          Book This Trip
        </button>
      </div>
    </div>
  )
}
