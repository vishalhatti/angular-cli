# Travel Booking Agents

A Python project that uses parallel agents to create holiday trip itineraries by simultaneously booking hotels and flights.

## Features

- **Parallel Agent Execution**: Hotel and Flight booking agents work concurrently
- **Async/Await Pattern**: Efficient asynchronous processing
- **Comprehensive Itinerary**: Combined results from both agents
- **Extensible Architecture**: Easy to add more agents (car rental, activities, etc.)

## Project Structure

```
travel-booking-agents/
├── agents/
│   ├── __init__.py
│   ├── base_agent.py       # Base agent class
│   ├── hotel_agent.py      # Hotel booking agent
│   └── flight_agent.py     # Flight booking agent
├── utils/
│   ├── __init__.py
│   └── itinerary.py        # Itinerary formatter
├── tests/
│   └── test_agents.py      # Unit tests
├── main.py                 # Main application entry point
├── requirements.txt        # Python dependencies
└── README.md
```

## Installation

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the main application:

```bash
python main.py
```

Or use it programmatically:

```python
from agents.hotel_agent import HotelBookingAgent
from agents.flight_agent import FlightBookingAgent
import asyncio

async def main():
    # Create agents
    hotel_agent = HotelBookingAgent()
    flight_agent = FlightBookingAgent()
    
    # Define trip parameters
    trip_params = {
        "destination": "Paris",
        "origin": "New York",
        "check_in": "2025-12-20",
        "check_out": "2025-12-27",
        "guests": 2
    }
    
    # Run agents in parallel
    results = await asyncio.gather(
        hotel_agent.book(trip_params),
        flight_agent.book(trip_params)
    )
    
    print(results)

asyncio.run(main())
```

## Example Output

```
=== Holiday Trip Itinerary ===

Destination: Paris, France
Travel Dates: 2025-12-20 to 2025-12-27
Number of Guests: 2

--- Flight Details ---
Outbound Flight: NY123
  Departure: New York (JFK) at 2025-12-20 18:00
  Arrival: Paris (CDG) at 2025-12-21 08:00
  Duration: 8h 0m
  Price: $850.00 per person

Return Flight: NY456
  Departure: Paris (CDG) at 2025-12-27 10:00
  Arrival: New York (JFK) at 2025-12-27 13:00
  Duration: 9h 0m
  Price: $900.00 per person

Total Flight Cost: $3,500.00

--- Hotel Details ---
Hotel: Grand Hotel Paris
  Address: 123 Champs-Élysées, Paris, France
  Check-in: 2025-12-20
  Check-out: 2025-12-27
  Room Type: Deluxe Double Room
  Nights: 7
  Price per Night: $250.00
  Amenities: WiFi, Breakfast, Gym, Pool

Total Hotel Cost: $1,750.00

--- Total Trip Cost ---
$5,250.00

Booking Status: ✓ Confirmed
```

## Extending the Project

To add more agents (e.g., car rental, activities):

1. Create a new agent class inheriting from `BaseAgent`
2. Implement the `book()` method
3. Add it to the parallel execution in `main.py`

## Testing

Run tests:
```bash
python -m pytest tests/
```

## License

MIT
