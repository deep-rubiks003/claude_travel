export interface Activity {
  type: string;
  title: string;
  description: string;
  start_time?: string;
  end_time?: string;
  location?: string;
  cost?: number;
  booking_required?: boolean;
  notes?: string;
}

export interface DayPlan {
  day_number: number;
  date?: string;
  theme: string;
  activities: Activity[];
}

export interface Flight {
  airline: string;
  flight_number: string;
  departure_airport: string;
  arrival_airport: string;
  departure_time: string;
  arrival_time: string;
  duration: string;
  price: number;
  cabin_class: string;
}

export interface Hotel {
  name: string;
  address: string;
  check_in: string;
  check_out: string;
  room_type: string;
  price_per_night: number;
  total_price: number;
  amenities: string[];
  rating: number;
}

export interface Experience {
  title: string;
  type: string;
  description: string;
  location: string;
  duration: string;
  price: number;
  rating: number;
  booking_url?: string;
}

export interface Itinerary {
  destination: string;
  duration_days: number;
  start_date?: string;
  end_date?: string;
  travelers: number;
  days: DayPlan[];
  flights: Flight[];
  hotels: Hotel[];
  experiences: Experience[];
  total_estimated_cost: number;
  currency: string;
  created_at?: string;
}

export interface Ticket {
  type: string;
  confirmation: string;
  details: Flight | Hotel;
  qr_code: string;
}

export interface Booking {
  booking_id: string;
  status: string;
  confirmation_code: string;
  itinerary: Itinerary;
  tickets: Ticket[];
}

export interface ChatMessage {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}
