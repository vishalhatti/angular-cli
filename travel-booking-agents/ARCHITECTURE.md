# Travel Booking Agents - Architecture Documentation

## Overview

This project implements a parallel agent system for booking holiday trips. It demonstrates how multiple agents can work concurrently to accomplish a complex task more efficiently than sequential processing.

## Architecture

### Core Concepts

1. **Parallel Execution**: Both agents run simultaneously using Python's `asyncio.gather()`
2. **Agent Pattern**: Each agent is a self-contained unit responsible for a specific booking task
3. **Async/Await**: Non-blocking I/O operations for efficient resource utilization
4. **Extensibility**: Easy to add new agents (car rental, activities, restaurants, etc.)

### Component Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         Main Application                     │
│                          (main.py)                           │
└────────────────┬────────────────────────────┬────────────────┘
                 │                            │
                 │ asyncio.gather()           │
                 │                            │
        ┌────────▼────────┐          ┌───────▼────────┐
        │  Hotel Agent    │          │  Flight Agent  │
        │                 │          │                │
        │ - Search hotels │          │ - Search flights│
        │ - Calculate cost│          │ - Round trip   │
        │ - Book room     │          │ - Book tickets │
        └────────┬────────┘          └───────┬────────┘
                 │                            │
                 └────────────┬───────────────┘
                              │
                    ┌─────────▼──────────┐
                    │ Itinerary Formatter│
                    │                    │
                    │ - Combine results  │
                    │ - Format output    │
                    └────────────────────┘
```

## Class Hierarchy

```
BaseAgent (Abstract)
├── HotelBookingAgent
└── FlightBookingAgent
```

### BaseAgent

The abstract base class that all agents inherit from.

**Responsibilities:**
- Define the agent interface (`book()` method)
- Provide common utilities (logging, API simulation)
- Manage agent state

**Key Methods:**
- `book(trip_params)`: Abstract method implemented by subclasses
- `_simulate_api_call(delay)`: Simulates network latency
- `_log(message)`: Logs with agent name prefix

### HotelBookingAgent

Handles hotel search and booking.

**Responsibilities:**
- Search available hotels
- Calculate total cost (nights × price_per_night)
- Generate booking confirmation

**Data Managed:**
- Hotel database (name, address, rating, price, amenities)
- Booking reference
- Check-in/check-out dates
- Guest count

### FlightBookingAgent

Handles flight search and booking.

**Responsibilities:**
- Search outbound and return flights
- Generate flight details (times, duration, aircraft)
- Calculate total cost for all passengers

**Data Managed:**
- Airlines and aircraft types
- Flight numbers and schedules
- Airport codes
- Pricing per passenger

## Data Flow

```
1. User Input (trip_params)
   ↓
2. Main Application
   ↓
3. Parallel Agent Execution
   ├─→ Hotel Agent → Hotel Booking Result
   └─→ Flight Agent → Flight Booking Result
   ↓
4. Results Collection (asyncio.gather)
   ↓
5. Itinerary Formatting
   ↓
6. Display to User
```

## Parallel Execution

### How It Works

```python
# Both agents start simultaneously
results = await asyncio.gather(
    hotel_agent.book(trip_params),    # Agent 1
    flight_agent.book(trip_params)    # Agent 2
)
```

### Timeline Comparison

**Sequential Execution (Slow):**
```
Hotel Agent:  [====5s====]
Flight Agent:              [====6s====]
Total Time: 11 seconds
```

**Parallel Execution (Fast):**
```
Hotel Agent:  [====5s====]
Flight Agent: [====6s====]
Total Time: 6 seconds (max of both)
```

## Extending the System

### Adding a New Agent

1. Create a new agent class:

```python
from agents.base_agent import BaseAgent

class CarRentalAgent(BaseAgent):
    def __init__(self):
        super().__init__("Car Rental Agent")
    
    async def book(self, trip_params):
        self._log("Searching for rental cars...")
        # Implementation here
        return {
            "agent": self.agent_name,
            "status": "confirmed",
            # ... other details
        }
```

2. Add to parallel execution:

```python
car_agent = CarRentalAgent()

results = await asyncio.gather(
    hotel_agent.book(trip_params),
    flight_agent.book(trip_params),
    car_agent.book(trip_params)  # New agent
)
```

3. Update itinerary formatter to handle new result type

## Error Handling

The system uses `return_exceptions=True` in `asyncio.gather()` to handle failures gracefully:

```python
results = await asyncio.gather(
    hotel_agent.book(trip_params),
    flight_agent.book(trip_params),
    return_exceptions=True  # Prevents one failure from stopping all
)
```

## Testing Strategy

### Unit Tests
- Test each agent independently
- Verify booking logic and calculations
- Check data structure integrity

### Integration Tests
- Test parallel execution
- Verify agent coordination
- Check result aggregation

### Test Coverage
```bash
python -m pytest tests/ -v --cov=agents --cov=utils
```

## Performance Considerations

1. **Async I/O**: Non-blocking operations allow efficient resource usage
2. **Parallel Execution**: Reduces total execution time
3. **Simulated Delays**: Represent real-world API latency
4. **Scalability**: Can easily add more agents without blocking

## Real-World Integration

To integrate with real APIs:

1. Replace `_simulate_api_call()` with actual HTTP requests
2. Use `aiohttp` for async HTTP calls
3. Add authentication and API key management
4. Implement retry logic and error handling
5. Add rate limiting and request throttling

Example:

```python
import aiohttp

async def book(self, trip_params):
    async with aiohttp.ClientSession() as session:
        async with session.post(
            'https://api.hotel-booking.com/search',
            json=trip_params,
            headers={'Authorization': f'Bearer {API_KEY}'}
        ) as response:
            return await response.json()
```

## Configuration

Future enhancements could include:

- Configuration file (YAML/JSON) for agent settings
- Environment variables for API keys
- Database integration for persistent bookings
- Caching layer for repeated searches
- Webhook notifications for booking confirmations

## Security Considerations

1. **API Keys**: Store in environment variables, never in code
2. **Input Validation**: Validate all trip parameters
3. **Rate Limiting**: Prevent API abuse
4. **Data Encryption**: Encrypt sensitive booking information
5. **Audit Logging**: Track all booking operations

## Monitoring and Observability

Recommended additions:

1. **Logging**: Structured logging with levels (DEBUG, INFO, ERROR)
2. **Metrics**: Track booking success rates, response times
3. **Tracing**: Distributed tracing for agent coordination
4. **Alerting**: Notify on failures or performance degradation

## Conclusion

This architecture provides a solid foundation for a scalable, maintainable travel booking system. The parallel agent pattern can be applied to many other domains where multiple independent tasks need to be coordinated efficiently.
