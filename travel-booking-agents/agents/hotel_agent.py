"""
Hotel Booking Agent

Handles hotel search and booking operations.
"""

from typing import Dict, Any
from datetime import datetime
from dateutil import parser
import random
from .base_agent import BaseAgent


class HotelBookingAgent(BaseAgent):
    """
    Agent responsible for searching and booking hotels.
    """
    
    def __init__(self):
        super().__init__("Hotel Agent")
        self.available_hotels = [
            {
                "name": "Grand Hotel Paris",
                "address": "123 Champs-Élysées, Paris, France",
                "rating": 4.5,
                "price_per_night": 250.00,
                "room_type": "Deluxe Double Room",
                "amenities": ["WiFi", "Breakfast", "Gym", "Pool"]
            },
            {
                "name": "Luxury Suites Paris",
                "address": "456 Rue de Rivoli, Paris, France",
                "rating": 4.8,
                "price_per_night": 350.00,
                "room_type": "Executive Suite",
                "amenities": ["WiFi", "Breakfast", "Spa", "Concierge", "Room Service"]
            },
            {
                "name": "Budget Inn Paris",
                "address": "789 Boulevard Saint-Germain, Paris, France",
                "rating": 3.8,
                "price_per_night": 120.00,
                "room_type": "Standard Double Room",
                "amenities": ["WiFi", "Breakfast"]
            },
            {
                "name": "Boutique Hotel Marais",
                "address": "321 Rue des Francs Bourgeois, Paris, France",
                "rating": 4.6,
                "price_per_night": 280.00,
                "room_type": "Superior Room",
                "amenities": ["WiFi", "Breakfast", "Bar", "Garden"]
            }
        ]
    
    async def book(self, trip_params: Dict[str, Any]) -> Dict[str, Any]:
        """
        Books a hotel based on trip parameters.
        
        Args:
            trip_params: Dictionary containing:
                - destination: Destination city
                - check_in: Check-in date (YYYY-MM-DD)
                - check_out: Check-out date (YYYY-MM-DD)
                - guests: Number of guests
                
        Returns:
            Dictionary containing hotel booking details
        """
        self._log("Starting hotel search...")
        self.status = "searching"
        
        # Extract parameters
        destination = trip_params.get("destination", "Unknown")
        check_in = trip_params.get("check_in")
        check_out = trip_params.get("check_out")
        guests = trip_params.get("guests", 1)
        
        # Simulate API call to search hotels
        await self._simulate_api_call(2.0)
        self._log(f"Searching hotels in {destination}...")
        
        # Calculate number of nights
        check_in_date = parser.parse(check_in)
        check_out_date = parser.parse(check_out)
        nights = (check_out_date - check_in_date).days
        
        # Select a hotel (simulate selection logic)
        await self._simulate_api_call(1.5)
        selected_hotel = random.choice(self.available_hotels)
        self._log(f"Found hotel: {selected_hotel['name']}")
        
        # Calculate total cost
        total_cost = selected_hotel['price_per_night'] * nights
        
        # Simulate booking confirmation
        await self._simulate_api_call(1.0)
        booking_reference = f"HTL-{random.randint(100000, 999999)}"
        
        self.status = "completed"
        self._log(f"Hotel booking confirmed! Reference: {booking_reference}")
        
        return {
            "agent": self.agent_name,
            "status": "confirmed",
            "booking_reference": booking_reference,
            "hotel_name": selected_hotel['name'],
            "address": selected_hotel['address'],
            "rating": selected_hotel['rating'],
            "room_type": selected_hotel['room_type'],
            "check_in": check_in,
            "check_out": check_out,
            "nights": nights,
            "guests": guests,
            "price_per_night": selected_hotel['price_per_night'],
            "total_cost": total_cost,
            "amenities": selected_hotel['amenities'],
            "cancellation_policy": "Free cancellation up to 48 hours before check-in"
        }
