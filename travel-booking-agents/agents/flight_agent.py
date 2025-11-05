"""
Flight Booking Agent

Handles flight search and booking operations.
"""

from typing import Dict, Any, List
from datetime import datetime, timedelta
from dateutil import parser
import random
from .base_agent import BaseAgent


class FlightBookingAgent(BaseAgent):
    """
    Agent responsible for searching and booking flights.
    """
    
    def __init__(self):
        super().__init__("Flight Agent")
        self.airlines = ["Air France", "Delta", "United", "British Airways", "Lufthansa"]
        self.aircraft_types = ["Boeing 777", "Airbus A380", "Boeing 787", "Airbus A350"]
    
    async def book(self, trip_params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Books flights based on trip parameters.
        
        Args:
            trip_params: Dictionary containing:
                - origin: Origin city
                - destination: Destination city
                - check_in: Departure date (YYYY-MM-DD)
                - check_out: Return date (YYYY-MM-DD)
                - guests: Number of passengers
                
        Returns:
            Dictionary containing flight booking details
        """
        self._log("Starting flight search...")
        self.status = "searching"
        
        # Extract parameters
        origin = trip_params.get("origin", "Unknown")
        destination = trip_params.get("destination", "Unknown")
        departure_date = trip_params.get("check_in")
        return_date = trip_params.get("check_out")
        passengers = trip_params.get("guests", 1)
        
        # Simulate API call to search flights
        await self._simulate_api_call(2.5)
        self._log(f"Searching flights from {origin} to {destination}...")
        
        # Generate outbound flight
        await self._simulate_api_call(1.0)
        outbound_flight = self._generate_flight(
            origin, destination, departure_date, is_outbound=True
        )
        self._log(f"Found outbound flight: {outbound_flight['flight_number']}")
        
        # Generate return flight
        await self._simulate_api_call(1.0)
        return_flight = self._generate_flight(
            destination, origin, return_date, is_outbound=False
        )
        self._log(f"Found return flight: {return_flight['flight_number']}")
        
        # Calculate total cost
        total_cost = (outbound_flight['price'] + return_flight['price']) * passengers
        
        # Simulate booking confirmation
        await self._simulate_api_call(1.5)
        booking_reference = f"FLT-{random.randint(100000, 999999)}"
        
        self.status = "completed"
        self._log(f"Flight booking confirmed! Reference: {booking_reference}")
        
        return {
            "agent": self.agent_name,
            "status": "confirmed",
            "booking_reference": booking_reference,
            "passengers": passengers,
            "outbound_flight": outbound_flight,
            "return_flight": return_flight,
            "total_cost": total_cost,
            "booking_class": "Economy",
            "baggage_allowance": "2 checked bags per passenger"
        }
    
    def _generate_flight(self, origin: str, destination: str, date: str, is_outbound: bool) -> Dict[str, Any]:
        """
        Generates flight details.
        
        Args:
            origin: Origin city
            destination: Destination city
            date: Flight date
            is_outbound: Whether this is an outbound flight
            
        Returns:
            Dictionary containing flight details
        """
        airline = random.choice(self.airlines)
        flight_number = f"{airline[:2].upper()}{random.randint(100, 999)}"
        aircraft = random.choice(self.aircraft_types)
        
        # Parse date and add departure time
        flight_date = parser.parse(date)
        
        if is_outbound:
            departure_time = flight_date.replace(hour=18, minute=0)
            duration_hours = random.randint(7, 10)
        else:
            departure_time = flight_date.replace(hour=10, minute=0)
            duration_hours = random.randint(8, 11)
        
        arrival_time = departure_time + timedelta(hours=duration_hours)
        
        # Generate origin and destination codes
        origin_code = self._get_airport_code(origin)
        dest_code = self._get_airport_code(destination)
        
        # Generate price
        base_price = random.uniform(600, 1200)
        price = round(base_price, 2)
        
        return {
            "flight_number": flight_number,
            "airline": airline,
            "aircraft": aircraft,
            "origin": origin,
            "origin_code": origin_code,
            "destination": destination,
            "destination_code": dest_code,
            "departure_time": departure_time.strftime("%Y-%m-%d %H:%M"),
            "arrival_time": arrival_time.strftime("%Y-%m-%d %H:%M"),
            "duration": f"{duration_hours}h 0m",
            "price": price,
            "stops": 0
        }
    
    def _get_airport_code(self, city: str) -> str:
        """
        Gets airport code for a city.
        
        Args:
            city: City name
            
        Returns:
            Airport code
        """
        airport_codes = {
            "New York": "JFK",
            "Paris": "CDG",
            "London": "LHR",
            "Tokyo": "NRT",
            "Dubai": "DXB",
            "Singapore": "SIN",
            "Los Angeles": "LAX",
            "Sydney": "SYD",
            "Frankfurt": "FRA",
            "Amsterdam": "AMS"
        }
        return airport_codes.get(city, "XXX")
