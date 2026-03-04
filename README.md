# Drift MVP - Multi-Agent AI Travel Platform

A proof-of-concept implementation of Drift, an AI-powered travel execution platform that converts natural-language intent into fully completed bookings.

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        User Interface                           │
│                    (React + Tailwind CSS)                       │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Azure API Management                         │
│              (Security, Auth, Rate Limiting)                    │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                     Orchestrator Agent                          │
│         (Parses requests, coordinates specialists)              │
└─────────────────────────────────────────────────────────────────┘
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
┌───────────────┐   ┌─────────────────┐   ┌───────────────┐
│Planner Agent  │   │Booking Agent    │   │Experience Agt │
│(Itineraries)  │   │(Flights/Hotels) │   │(Activities)   │
└───────────────┘   └─────────────────┘   └───────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Shared Memory Layer                        │
│              (Cosmos DB Mock - Session State)                   │
└─────────────────────────────────────────────────────────────────┘
```

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
cd drift-mvp/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`
API docs at `http://localhost:8000/docs`

### Frontend Setup

```bash
cd drift-mvp/frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

The UI will be available at `http://localhost:5173`

## Usage

1. Open the frontend in your browser
2. Enter a natural language travel request, e.g.:
   - "Plan a 3-day trip to Paris next month"
   - "Weekend getaway to London"
   - "5-day adventure in Tokyo"
3. Review the generated itinerary
4. Click "Book This Trip" to proceed with mock booking
5. Enter mock payment details (any valid format works)
6. Receive confirmation with tickets

## Project Structure

```
drift-mvp/
├── backend/
│   ├── main.py                 # FastAPI application
│   ├── agents/
│   │   ├── base.py            # Base agent class
│   │   ├── orchestrator.py    # Main coordinator
│   │   ├── planner.py         # Itinerary generation
│   │   ├── booking.py         # Flight/hotel booking
│   │   ├── experience.py      # Activity suggestions
│   │   └── transaction.py     # Payment processing
│   ├── memory/
│   │   └── session_store.py   # Shared memory (Cosmos DB mock)
│   ├── models/
│   │   ├── request.py         # Request models
│   │   └── itinerary.py       # Itinerary models
│   ├── services/
│   │   └── documents.py       # Document generation
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── App.tsx            # Main application
    │   ├── types.ts           # TypeScript types
    │   └── components/
    │       ├── ChatInterface.tsx
    │       ├── ItineraryDisplay.tsx
    │       ├── BookingStatus.tsx
    │       └── ConfirmationView.tsx
    └── package.json
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/api/request` | Submit travel request |
| GET | `/api/status/{session_id}` | Get booking status |
| POST | `/api/book` | Confirm booking |
| GET | `/api/bookings/{user_id}` | Get user bookings |

## Multi-Agent Architecture

### Orchestrator Agent
- Analyzes natural language requests
- Extracts destination, duration, and preferences
- Coordinates specialist agents
- Aggregates results into final output

### Planner Agent
- Creates day-wise itineraries
- Considers user interests and travel style
- Uses destination templates for popular cities

### Booking Agent
- Searches for flights and hotels
- Returns multiple options at different price points
- Mock integration (ready for real API connection)

### Experience Agent
- Suggests curated activities
- Matches interests with local attractions
- Provides ratings and pricing

### Transaction Agent
- Processes payments securely
- Generates confirmation codes
- Handles rollback on failures

## Technology Stack

### Backend
- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation
- **Uvicorn** - ASGI server

### Frontend
- **React 18** - UI framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Vite** - Build tool
- **Axios** - HTTP client

### Azure Services (Mocked for MVP)
- Azure OpenAI - AI reasoning
- Azure AI Agent Service - Agent management
- Azure Cosmos DB - Session storage
- Azure Blob Storage - Document storage
- Azure API Management - API gateway

## Extending the MVP

### Adding Real API Integrations

Replace mock services in `backend/services/` with real implementations:

```python
# Example: Real flight API
async def search_flights(destination, dates):
    response = await httpx.post(
        "https://api.airline.com/search",
        json={"destination": destination, "dates": dates}
    )
    return response.json()
```

### Adding New Agents

1. Create new agent class in `backend/agents/`:
```python
from agents.base import BaseAgent

class WeatherAgent(BaseAgent):
    async def execute(self, session_id, task_data):
        # Fetch weather data
        return {"forecast": "..."}
```

2. Register in `OrchestratorAgent`

### Connecting to Azure

```python
# Cosmos DB connection
from azure.cosmos import CosmosClient

client = CosmosClient.connect(
    account_uri=os.environ["COSMOS_URI"],
    credential=os.environ["COSMOS_KEY"]
)
```

## License

MIT License - See LICENSE file for details.

## Support

For questions or issues, contact: support@drift.travel
