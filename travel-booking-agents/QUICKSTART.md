# Quick Start Guide

## Installation

1. **Install dependencies:**
```bash
pip3 install -r requirements.txt
```

## Running the Application

### Basic Usage

Run the main application:
```bash
python3 main.py
```

This will book a sample trip from New York to Paris with 2 guests.

### Custom Trip Parameters

Edit `main.py` and modify the `trip_params` dictionary:

```python
trip_params = {
    "origin": "Los Angeles",        # Your departure city
    "destination": "Tokyo",         # Your destination
    "check_in": "2026-01-15",      # Check-in date (YYYY-MM-DD)
    "check_out": "2026-01-22",     # Check-out date (YYYY-MM-DD)
    "guests": 3                     # Number of guests
}
```

### Run Examples

See different usage patterns:
```bash
python3 example_usage.py
```

## Testing

Run all tests:
```bash
python3 -m pytest tests/ -v
```

Run with coverage:
```bash
python3 -m pytest tests/ -v --cov=agents --cov=utils
```

## Project Structure

```
travel-booking-agents/
├── agents/                 # Agent implementations
│   ├── base_agent.py      # Base class for all agents
│   ├── hotel_agent.py     # Hotel booking agent
│   └── flight_agent.py    # Flight booking agent
├── utils/                  # Utility modules
│   └── itinerary.py       # Itinerary formatter
├── tests/                  # Unit tests
│   └── test_agents.py     # Agent tests
├── main.py                 # Main application
├── example_usage.py        # Usage examples
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── ARCHITECTURE.md        # Architecture details
└── QUICKSTART.md          # This file
```

## Key Features

✅ **Parallel Execution**: Both agents work simultaneously  
✅ **Async/Await**: Efficient non-blocking operations  
✅ **Extensible**: Easy to add new agents  
✅ **Well-Tested**: Comprehensive unit tests  
✅ **Beautiful Output**: Formatted itinerary display  

## How It Works

1. **Create Agents**: Instantiate hotel and flight agents
2. **Define Trip**: Set origin, destination, dates, and guests
3. **Parallel Booking**: Both agents search and book simultaneously
4. **Combine Results**: Results are merged into a single itinerary
5. **Display**: Beautiful formatted output with all details

## Code Example

```python
import asyncio
from agents.hotel_agent import HotelBookingAgent
from agents.flight_agent import FlightBookingAgent

async def book_my_trip():
    # Create agents
    hotel_agent = HotelBookingAgent()
    flight_agent = FlightBookingAgent()
    
    # Define trip
    trip = {
        "origin": "New York",
        "destination": "Paris",
        "check_in": "2025-12-20",
        "check_out": "2025-12-27",
        "guests": 2
    }
    
    # Book in parallel (both agents work at the same time!)
    results = await asyncio.gather(
        hotel_agent.book(trip),
        flight_agent.book(trip)
    )
    
    return results

# Run it
asyncio.run(book_my_trip())
```

## Extending the System

Want to add a car rental agent? Here's how:

```python
from agents.base_agent import BaseAgent

class CarRentalAgent(BaseAgent):
    def __init__(self):
        super().__init__("Car Rental Agent")
    
    async def book(self, trip_params):
        self._log("Searching for rental cars...")
        await self._simulate_api_call(2.0)
        
        return {
            "agent": self.agent_name,
            "status": "confirmed",
            "car_type": "SUV",
            "price_per_day": 50.00,
            # ... more details
        }
```

Then add it to the parallel execution:

```python
car_agent = CarRentalAgent()

results = await asyncio.gather(
    hotel_agent.book(trip_params),
    flight_agent.book(trip_params),
    car_agent.book(trip_params)  # New!
)
```

## Troubleshooting

### Import Errors
Make sure you're in the project directory:
```bash
cd travel-booking-agents
```

### Missing Dependencies
Reinstall requirements:
```bash
pip3 install -r requirements.txt --force-reinstall
```

### Tests Failing
Check Python version (requires 3.7+):
```bash
python3 --version
```

## Next Steps

1. ✅ Run `python3 main.py` to see it in action
2. ✅ Read `ARCHITECTURE.md` to understand the design
3. ✅ Check `example_usage.py` for more patterns
4. ✅ Run tests with `pytest tests/`
5. ✅ Extend with your own agents!

## Support

For issues or questions:
- Check the README.md for detailed documentation
- Review ARCHITECTURE.md for design details
- Look at example_usage.py for code examples

Happy travels! 🌍✈️🏨
