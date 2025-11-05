#!/usr/bin/env python3
"""
Travel Booking Agents - Main Application

Demonstrates parallel execution of hotel and flight booking agents.
"""

import asyncio
from agents.hotel_agent import HotelBookingAgent
from agents.flight_agent import FlightBookingAgent
from utils.itinerary import ItineraryFormatter


async def book_trip(trip_params):
    """
    Books a complete trip using parallel agents.
    
    Args:
        trip_params: Dictionary containing trip parameters
        
    Returns:
        Tuple of (formatted_itinerary, booking_results)
    """
    print("\n🚀 Starting parallel booking agents...\n")
    
    # Create agent instances
    hotel_agent = HotelBookingAgent()
    flight_agent = FlightBookingAgent()
    
    # Run both agents in parallel using asyncio.gather
    # This allows both agents to work simultaneously
    booking_results = await asyncio.gather(
        hotel_agent.book(trip_params),
        flight_agent.book(trip_params),
        return_exceptions=True  # Handle exceptions gracefully
    )
    
    print("\n✅ All agents completed!\n")
    
    # Format the itinerary
    itinerary = ItineraryFormatter.format(trip_params, booking_results)
    
    return itinerary, booking_results


async def main():
    """
    Main application entry point.
    """
    print("=" * 60)
    print("🌍  TRAVEL BOOKING AGENTS SYSTEM  🌍".center(60))
    print("=" * 60)
    print("\nThis system uses parallel agents to book your holiday trip!")
    print("- Hotel Booking Agent: Searches and books hotels")
    print("- Flight Booking Agent: Searches and books flights")
    print("\nBoth agents work simultaneously for faster results.\n")
    
    # Define trip parameters
    trip_params = {
        "origin": "New York",
        "destination": "Paris",
        "check_in": "2025-12-20",
        "check_out": "2025-12-27",
        "guests": 2
    }
    
    print("📋 Trip Parameters:")
    print(f"   Origin: {trip_params['origin']}")
    print(f"   Destination: {trip_params['destination']}")
    print(f"   Check-in: {trip_params['check_in']}")
    print(f"   Check-out: {trip_params['check_out']}")
    print(f"   Guests: {trip_params['guests']}")
    print()
    
    # Book the trip
    try:
        itinerary, results = await book_trip(trip_params)
        
        # Display the itinerary
        print(itinerary)
        
        # Optional: Display raw results for debugging
        # print("\n📊 Raw Booking Results:")
        # for result in results:
        #     print(f"\n{result}")
        
    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        raise


if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())
