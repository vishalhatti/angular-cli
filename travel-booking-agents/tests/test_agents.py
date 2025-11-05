"""
Unit tests for booking agents
"""

import pytest
import asyncio
from agents.hotel_agent import HotelBookingAgent
from agents.flight_agent import FlightBookingAgent


@pytest.mark.asyncio
async def test_hotel_agent_booking():
    """Test hotel agent booking functionality."""
    agent = HotelBookingAgent()
    
    trip_params = {
        "destination": "Paris",
        "check_in": "2025-12-20",
        "check_out": "2025-12-27",
        "guests": 2
    }
    
    result = await agent.book(trip_params)
    
    # Verify result structure
    assert result is not None
    assert result["status"] == "confirmed"
    assert "booking_reference" in result
    assert result["nights"] == 7
    assert result["total_cost"] > 0
    assert len(result["amenities"]) > 0


@pytest.mark.asyncio
async def test_flight_agent_booking():
    """Test flight agent booking functionality."""
    agent = FlightBookingAgent()
    
    trip_params = {
        "origin": "New York",
        "destination": "Paris",
        "check_in": "2025-12-20",
        "check_out": "2025-12-27",
        "guests": 2
    }
    
    result = await agent.book(trip_params)
    
    # Verify result structure
    assert result is not None
    assert result["status"] == "confirmed"
    assert "booking_reference" in result
    assert "outbound_flight" in result
    assert "return_flight" in result
    assert result["passengers"] == 2
    assert result["total_cost"] > 0


@pytest.mark.asyncio
async def test_parallel_booking():
    """Test parallel execution of both agents."""
    hotel_agent = HotelBookingAgent()
    flight_agent = FlightBookingAgent()
    
    trip_params = {
        "origin": "New York",
        "destination": "Paris",
        "check_in": "2025-12-20",
        "check_out": "2025-12-27",
        "guests": 2
    }
    
    # Run both agents in parallel
    results = await asyncio.gather(
        hotel_agent.book(trip_params),
        flight_agent.book(trip_params)
    )
    
    # Verify both results
    assert len(results) == 2
    assert all(r["status"] == "confirmed" for r in results)
    
    # Verify one is hotel and one is flight
    agents = [r["agent"] for r in results]
    assert "Hotel Agent" in agents
    assert "Flight Agent" in agents


@pytest.mark.asyncio
async def test_hotel_agent_cost_calculation():
    """Test hotel cost calculation."""
    agent = HotelBookingAgent()
    
    trip_params = {
        "destination": "Paris",
        "check_in": "2025-12-20",
        "check_out": "2025-12-25",  # 5 nights
        "guests": 2
    }
    
    result = await agent.book(trip_params)
    
    # Verify cost calculation
    expected_cost = result["price_per_night"] * result["nights"]
    assert result["total_cost"] == expected_cost
    assert result["nights"] == 5


@pytest.mark.asyncio
async def test_flight_agent_round_trip():
    """Test flight agent creates round trip."""
    agent = FlightBookingAgent()
    
    trip_params = {
        "origin": "New York",
        "destination": "Paris",
        "check_in": "2025-12-20",
        "check_out": "2025-12-27",
        "guests": 1
    }
    
    result = await agent.book(trip_params)
    
    # Verify round trip
    outbound = result["outbound_flight"]
    return_flight = result["return_flight"]
    
    assert outbound["origin"] == "New York"
    assert outbound["destination"] == "Paris"
    assert return_flight["origin"] == "Paris"
    assert return_flight["destination"] == "New York"
    
    # Verify cost calculation
    expected_cost = (outbound["price"] + return_flight["price"]) * result["passengers"]
    assert result["total_cost"] == expected_cost
