# Drift Architecture

## System Overview

Drift is a multi-agent AI travel execution platform built on Azure's ecosystem. It converts natural-language travel requests into fully completed bookings through coordinated agent teamwork.

## Architecture Diagram

```mermaid
graph TB
    subgraph "User Layer"
        UI[React Web Interface]
    end

    subgraph "API & Security Layer"
        APIM[Azure API Management<br/>Auth, Rate Limiting]
    end

    subgraph "AI & Intelligence Layer"
        AOI[Azure OpenAI<br/>Reasoning Engine]
        AAS[Azure AI Agent Service<br/>Agent Management]
        AIS[Azure AI Search<br/>Knowledge Retrieval]
    end

    subgraph "Orchestration Layer"
        ORCH[Orchestrator Agent]
        PLAN[Planner Agent]
        BOOK[Booking Agent]
        EXP[Experience Agent]
        TRANS[Transaction Agent]
    end

    subgraph "Compute Layer"
        ACA[Azure Container Apps]
        AF[Azure Functions]
        ALA[Azure Logic Apps]
    end

    subgraph "Data Layer"
        COSMOS[(Azure Cosmos DB<br/>Session Memory)]
        BLOB[(Azure Blob Storage<br/>Documents)]
    end

    subgraph "External APIs"
        FLIGHT[Flight APIs<br/>Amadeus, Sabre]
        HOTEL[Hotel APIs<br/>Booking, Expedia]
        PAY[Payment Gateways<br/>Stripe, PayPal]
    end

    UI --> APIM
    APIM --> ORCH
    ORCH --> AOI
    ORCH --> AAS
    ORCH --> PLAN
    ORCH --> BOOK
    ORCH --> EXP
    ORCH --> TRANS
    PLAN --> COSMOS
    BOOK --> COSMOS
    EXP --> COSMOS
    TRANS --> COSMOS
    BOOK --> FLIGHT
    BOOK --> HOTEL
    TRANS --> PAY
    ACA --> ORCH
    AF --> BOOK
    ALA --> TRANS
    BLOB --> TRANS

    style ORCH fill:#0ea5e9,color:#fff
    style PLAN fill:#8b5cf6,color:#fff
    style BOOK fill:#ec4899,color:#fff
    style EXP fill:#10b981,color:#fff
    style TRANS fill:#f59e0b,color:#fff
```

## Data Flow

### 1. Request Ingestion
```
User Input → API Management → Orchestrator Agent
```

### 2. Intent Parsing
```
Orchestrator → Azure OpenAI → Parsed Request
  - Extract destination
  - Extract duration
  - Identify preferences
  - Detect interests
```

### 3. Parallel Agent Execution
```
┌─────────────────────────────────────────────┐
│          Orchestrator Dispatch              │
└─────────────────────────────────────────────┘
              │         │         │
              ▼         ▼         ▼
     ┌────────┐  ┌──────┐  ┌─────────┐
     │Planner │  │Booking│  │Experience│
     └────────┘  └──────┘  └─────────┘
          │           │           │
          ▼           ▼           ▼
     Itinerary   Flights/    Activities
                 Hotels
```

### 4. State Management
```
All Agents → Shared Memory (Cosmos DB) → Consistent State
```

### 5. Transaction Processing
```
User Confirmation → Transaction Agent → Payment Gateway
                                              │
                                              ▼
                                      Confirmation Package
                                      (Tickets, QR Codes)
```

## Agent Communication Protocol

Agents communicate through shared memory rather than direct calls:

```mermaid
sequenceDiagram
    participant U as User
    participant O as Orchestrator
    participant SM as Shared Memory
    participant P as Planner
    participant B as Booking
    participant T as Transaction

    U->>O: Natural Language Request
    O->>SM: Create Session
    O->>SM: Write Parsed Request

    O->>P: Trigger Planning
    P->>SM: Read Request
    P->>SM: Write Itinerary

    O->>B: Trigger Booking
    B->>SM: Read Itinerary
    B->>SM: Write Flight/Hotel Options

    O->>SM: Aggregate Results
    O->>U: Present Itinerary

    U->>O: Confirm Booking
    O->>T: Process Payment
    T->>SM: Read Booking Data
    T->>SM: Write Confirmation
    T->>U: Return Tickets
```

## Azure Services Mapping

| Service | Purpose | MVP Equivalent |
|---------|---------|----------------|
| Azure OpenAI | Natural language understanding | Hardcoded templates |
| Azure AI Agent Service | Agent lifecycle management | Python classes |
| Azure AI Search | Destination knowledge base | In-memory dictionaries |
| Azure Cosmos DB | Session/memory storage | In-memory dict |
| Azure Blob Storage | Document storage | JSON responses |
| Azure API Management | API gateway | FastAPI CORS |
| Azure Container Apps | Compute hosting | Local uvicorn |
| Azure Functions | Event triggers | Direct calls |
| Azure Logic Apps | Workflow automation | Sequential code |

## Security Architecture

```mermaid
graph LR
    subgraph "External"
        USER[User]
        EXT[External APIs]
    end

    subgraph "Azure"
        APIM[API Management]
        AUTH[Authentication]
        RL[Rate Limiting]
    end

    subgraph "Application"
        AGENTS[Agents]
        DATA[Data Layer]
    end

    USER --> APIM
    APIM --> AUTH
    APIM --> RL
    AUTH --> AGENTS
    RL --> AGENTS
    AGENTS --> DATA
    AGENTS --> EXT

    style APIM fill:#0ea5e9,color:#fff
    style AUTH fill:#10b981,color:#fff
    style RL fill:#f59e0b,color:#fff
```

### Security Layers

1. **API Management**
   - JWT token validation
   - API key authentication
   - Rate limiting per user
   - Request/response logging

2. **Agent Isolation**
   - Each agent has scoped permissions
   - No direct inter-agent access
   - All communication through shared memory

3. **Data Protection**
   - Encryption at rest (Cosmos DB)
   - Encryption in transit (TLS)
   - Session-based access control

## Scalability Design

### Horizontal Scaling
- Container Apps auto-scales based on CPU/memory
- Cosmos DB partitioned by session_id
- Stateless agent design

### Load Distribution
```
Load Balancer → Multiple Container Instances
                     │
                     ├── Instance 1: Orchestrator + Planner
                     ├── Instance 2: Booking + Experience
                     └── Instance 3: Transaction
```

### Caching Strategy
- Hot sessions cached in Redis
- Destination templates pre-loaded
- API responses cached (5 min TTL)

## Monitoring & Observability

```mermaid
graph TB
    APP[Application] --> APPINS[Application Insights]
    APPINS --> DASH[Dashboards]
    APPINS --> ALERT[Alerts]

    subgraph "Metrics Tracked"
        CPU[CPU Usage]
        MEM[Memory Usage]
        LAT[API Latency]
        ERR[Error Rates]
        AGT[Agent Execution Time]
    end

    APPINS --> CPU
    APPINS --> MEM
    APPINS --> LAT
    APPINS --> ERR
    APPINS --> AGT
```

## Disaster Recovery

| Scenario | Recovery Strategy |
|----------|-------------------|
| Agent failure | Retry with exponential backoff |
| Database outage | Read from cache, queue writes |
| API failure | Fallback to cached data |
| Region failure | Geo-replicated Cosmos DB failover |

## Cost Optimization

1. **Right-sizing**: Match container size to workload
2. **Reserved capacity**: Pre-purchase for predictable workloads
3. **Cold start mitigation**: Keep minimum instances warm
4. **Storage tiering**: Hot/cold data separation
