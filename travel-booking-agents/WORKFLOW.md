# Travel Booking Agents - Workflow Diagram

## Visual Workflow

### Step 1: User Input
```
┌─────────────────────────────────────┐
│         User Provides Trip          │
│            Parameters               │
│                                     │
│  • Origin: New York                 │
│  • Destination: Paris               │
│  • Check-in: 2025-12-20            │
│  • Check-out: 2025-12-27           │
│  • Guests: 2                        │
└─────────────────────────────────────┘
                 │
                 ▼
```

### Step 2: Agent Initialization
```
┌─────────────────────────────────────┐
│        Main Application             │
│         (main.py)                   │
│                                     │
│  Creates two agent instances:       │
│  1. HotelBookingAgent()            │
│  2. FlightBookingAgent()           │
└─────────────────────────────────────┘
                 │
                 ▼
```

### Step 3: Parallel Execution
```
┌─────────────────────────────────────┐
│    asyncio.gather() starts both     │
│       agents simultaneously         │
└─────────────────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
        ▼                 ▼
┌──────────────┐  ┌──────────────┐
│ Hotel Agent  │  │ Flight Agent │
│              │  │              │
│ Timeline:    │  │ Timeline:    │
│ 0s: Start    │  │ 0s: Start    │
│ 2s: Search   │  │ 2.5s: Search │
│ 3.5s: Select │  │ 3.5s: Outbnd │
│ 4.5s: Book   │  │ 4.5s: Return │
│ 5s: Done ✓   │  │ 6s: Done ✓   │
└──────────────┘  └──────────────┘
        │                 │
        └────────┬────────┘
                 ▼
```

### Step 4: Results Collection
```
┌─────────────────────────────────────┐
│    asyncio.gather() collects        │
│         both results                │
│                                     │
│  [hotel_result, flight_result]     │
└─────────────────────────────────────┘
                 │
                 ▼
```

### Step 5: Formatting
```
┌─────────────────────────────────────┐
│      ItineraryFormatter             │
│                                     │
│  Combines both results into a       │
│  beautiful formatted itinerary      │
└─────────────────────────────────────┘
                 │
                 ▼
```

### Step 6: Output
```
┌─────────────────────────────────────┐
│     Display to User                 │
│                                     │
│  ✈️  Flight: FLT-979537             │
│  🏨 Hotel: HTL-585764               │
│  💰 Total: $4,427.36                │
│  ✅ Status: Confirmed               │
└─────────────────────────────────────┘
```

## Detailed Agent Workflow

### Hotel Booking Agent Flow
```
┌─────────────────────────────────────┐
│  1. Receive trip parameters         │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  2. Simulate API call (2s)          │
│     "Searching hotels..."           │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  3. Calculate nights                │
│     check_out - check_in = 7 nights │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  4. Select hotel from database      │
│     (random selection for demo)     │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  5. Calculate total cost            │
│     price_per_night × nights        │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  6. Generate booking reference      │
│     HTL-XXXXXX                      │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  7. Return booking result           │
│     {status, reference, details}    │
└─────────────────────────────────────┘
```

### Flight Booking Agent Flow
```
┌─────────────────────────────────────┐
│  1. Receive trip parameters         │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  2. Simulate API call (2.5s)        │
│     "Searching flights..."          │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  3. Generate outbound flight        │
│     • Flight number                 │
│     • Departure/arrival times       │
│     • Duration                      │
│     • Price                         │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  4. Generate return flight          │
│     • Flight number                 │
│     • Departure/arrival times       │
│     • Duration                      │
│     • Price                         │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  5. Calculate total cost            │
│     (outbound + return) × passengers│
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  6. Generate booking reference      │
│     FLT-XXXXXX                      │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  7. Return booking result           │
│     {status, reference, flights}    │
└─────────────────────────────────────┘
```

## Timing Comparison

### Sequential Execution (Old Way)
```
Time: 0s ────────────────────────────────────────────────> 11s

Hotel:  [==========5s==========]
Flight:                         [===========6s===========]

Total Time: 11 seconds
```

### Parallel Execution (Our Way)
```
Time: 0s ────────────────────────────────────────────────> 6s

Hotel:  [==========5s==========]
Flight: [===========6s===========]

Total Time: 6 seconds (45% faster!)
```

## Error Handling Flow

```
┌─────────────────────────────────────┐
│    asyncio.gather() with            │
│    return_exceptions=True           │
└─────────────────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
        ▼                 ▼
┌──────────────┐  ┌──────────────┐
│ Hotel Agent  │  │ Flight Agent │
│              │  │              │
│ Success ✓    │  │ Error ✗      │
└──────────────┘  └──────────────┘
        │                 │
        └────────┬────────┘
                 ▼
┌─────────────────────────────────────┐
│  Both results returned              │
│  (including exceptions)             │
│                                     │
│  [hotel_result, exception_object]  │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  Handle gracefully                  │
│  • Show successful bookings         │
│  • Report errors                    │
│  • Partial results still useful     │
└─────────────────────────────────────┘
```

## Data Flow

```
┌─────────────────────────────────────┐
│         Input Data                  │
│                                     │
│  trip_params = {                    │
│    "origin": "New York",            │
│    "destination": "Paris",          │
│    "check_in": "2025-12-20",       │
│    "check_out": "2025-12-27",      │
│    "guests": 2                      │
│  }                                  │
└─────────────────────────────────────┘
                 │
        ┌────────┴────────┐
        │                 │
        ▼                 ▼
┌──────────────┐  ┌──────────────┐
│ Hotel Result │  │ Flight Result│
│              │  │              │
│ {            │  │ {            │
│  agent: "...",│  │  agent: "...",│
│  status: "...",│  │  status: "...",│
│  reference:..,│  │  reference:..,│
│  hotel_name:..,│  │  outbound: {},│
│  total_cost:..,│  │  return: {},  │
│  ...         │  │  total_cost:..,│
│ }            │  │  ...         │
│              │  │ }            │
└──────────────┘  └──────────────┘
        │                 │
        └────────┬────────┘
                 ▼
┌─────────────────────────────────────┐
│      Combined Itinerary             │
│                                     │
│  • Trip overview                    │
│  • Flight details                   │
│  • Hotel details                    │
│  • Total cost                       │
│  • Booking references               │
└─────────────────────────────────────┘
```

## State Machine

### Agent States
```
┌─────────────┐
│ initialized │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  searching  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  completed  │
└─────────────┘
```

## Extensibility Example

### Adding a Car Rental Agent
```
Current:
┌──────────────┐  ┌──────────────┐
│ Hotel Agent  │  │ Flight Agent │
└──────────────┘  └──────────────┘

After Adding Car Agent:
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ Hotel Agent  │  │ Flight Agent │  │  Car Agent   │
└──────────────┘  └──────────────┘  └──────────────┘

All three run in parallel!
```

## Summary

This workflow demonstrates:
- ✅ Parallel execution for performance
- ✅ Clean separation of concerns
- ✅ Graceful error handling
- ✅ Extensible architecture
- ✅ Clear data flow
- ✅ Beautiful output formatting

The parallel agent pattern makes the system:
- **Faster**: 45% time reduction
- **Scalable**: Easy to add more agents
- **Maintainable**: Each agent is independent
- **Robust**: Failures don't cascade
