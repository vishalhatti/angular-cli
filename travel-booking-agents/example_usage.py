#!/usr/bin/env python3
"""
Example Usage of Travel Booking Agents

This script demonstrates different ways to use the booking agents.
"""

import asyncio
from agents.hotel_agent import HotelBookingAgent
from agents.flight_agent import FlightBookingAgent
from utils.itinerary import ItineraryFormatter


async def example_1_basic_usage():
    """
    Example 1: Basic usage with default parameters
    """
    print("\n" + "="*60)
    print("EXAMPLE 1: Basic Usage")
    print("="*60 + "\n")
    
    # Create agents
    hotel_agent = HotelBookingAgent()
    flight_agent = FlightBookingAgent()
    
    # Define trip
    trip_params = {
        "origin": "New York",
        "destination": "Paris",
        "check_in": "2025-12-20",
        "check_out": "2025-12-27",
        "guests": 2
    }
    
    # Book in parallel
    results = await asyncio.gather(
        hotel_agent.book(trip_params),
        flight_agent.book(trip_params)
    )
    
    # Display results
    itinerary = ItineraryFormatter.format(trip_params, results)
    print(itinerary)


async def example_2_sequential_booking():
    """
    Example 2: Sequential booking (not parallel)
    """
    print("\n" + "="*60)
    print("EXAMPLE 2: Sequential Booking (Slower)")
    print("="*60 + "\n")
    
    hotel_agent = HotelBookingAgent()
    flight_agent = FlightBookingAgent()
    
    trip_params = {
        "origin": "London",
        "destination": "Tokyo",
        "check_in": "2026-01-15",
        "check_out": "2026-01-22",
        "guests": 1
    }
    
    # Book sequentially (one after another)
    print("Booking hotel first...")
    hotel_result = await hotel_agent.book(trip_params)
    
    print("\nNow booking flight...")
    flight_result = await flight_agent.book(trip_params)
    
    print(f"\n✅ Hotel: {hotel_result['hotel_name']}")
    print(f"✅ Flights: {flight_result['outbound_flight']['flight_number']} & {flight_result['return_flight']['flight_number']}")


async def example_3_multiple_destinations():
    """
    Example 3: Booking multiple trips in parallel
    """
    print("\n" + "="*60)
    print("EXAMPLE 3: Multiple Destinations")
    print("="*60 + "\n")
    
    trips = [
        {
            "origin": "New York",
            "destination": "Paris",
            "check_in": "2025-12-20",
            "check_out": "2025-12-27",
            "guests": 2
        },
        {
            "origin": "Los Angeles",
            "destination": "Tokyo",
            "check_in": "2026-02-10",
            "check_out": "2026-02-17",
            "guests": 1
        }
    ]
    
    # Book all trips in parallel
    tasks = []
    for trip in trips:
        hotel_agent = HotelBookingAgent()
        flight_agent = FlightBookingAgent()
        tasks.extend([
            hotel_agent.book(trip),
            flight_agent.book(trip)
        ])
    
    results = await asyncio.gather(*tasks)
    
    print(f"✅ Booked {len(trips)} trips with {len(results)} total bookings!")
    
    # Group results by trip
    for i, trip in enumerate(trips):
        print(f"\nTrip {i+1}: {trip['origin']} → {trip['destination']}")
        trip_results = results[i*2:(i+1)*2]
        for result in trip_results:
            print(f"  - {result['agent']}: {result['booking_reference']}")


async def example_4_custom_agent_usage():
    """
    Example 4: Using agents with custom logic
    """
    print("\n" + "="*60)
    print("EXAMPLE 4: Custom Agent Usage")
    print("="*60 + "\n")
    
    hotel_agent = HotelBookingAgent()
    
    trip_params = {
        "destination": "Dubai",
        "check_in": "2026-03-01",
        "check_out": "2026-03-10",
        "guests": 4
    }
    
    # Book hotel
    hotel_result = await hotel_agent.book(trip_params)
    
    # Check if hotel meets requirements
    if hotel_result['rating'] >= 4.5:
        print(f"✅ Great! Found a {hotel_result['rating']}-star hotel: {hotel_result['hotel_name']}")
    else:
        print(f"⚠️  Hotel rating is {hotel_result['rating']}, you might want to search again")
    
    # Check amenities
    required_amenities = ["WiFi", "Pool", "Gym"]
    available_amenities = hotel_result['amenities']
    
    print(f"\nRequired amenities check:")
    for amenity in required_amenities:
        if amenity in available_amenities:
            print(f"  ✅ {amenity}")
        else:
            print(f"  ❌ {amenity} (not available)")


async def main():
    """
    Run all examples
    """
    print("\n" + "="*60)
    print("🌍  TRAVEL BOOKING AGENTS - USAGE EXAMPLES  🌍".center(60))
    print("="*60)
    
    # Run examples
    await example_1_basic_usage()
    
    # Uncomment to run other examples:
    # await example_2_sequential_booking()
    # await example_3_multiple_destinations()
    # await example_4_custom_agent_usage()
    
    print("\n" + "="*60)
    print("All examples completed!")
    print("="*60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())
