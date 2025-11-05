"""
Itinerary Formatter

Formats booking results into a readable itinerary.
"""

from typing import Dict, Any, List


class ItineraryFormatter:
    """
    Formats booking results into a human-readable itinerary.
    """
    
    @staticmethod
    def format(trip_params: Dict[str, Any], booking_results: List[Dict[str, Any]]) -> str:
        """
        Formats booking results into an itinerary.
        
        Args:
            trip_params: Original trip parameters
            booking_results: List of booking results from agents
            
        Returns:
            Formatted itinerary string
        """
        # Separate results by agent type
        flight_booking = None
        hotel_booking = None
        
        for result in booking_results:
            if "Flight Agent" in result.get("agent", ""):
                flight_booking = result
            elif "Hotel Agent" in result.get("agent", ""):
                hotel_booking = result
        
        # Build itinerary
        lines = []
        lines.append("=" * 60)
        lines.append("🌍  HOLIDAY TRIP ITINERARY  🌍".center(60))
        lines.append("=" * 60)
        lines.append("")
        
        # Trip overview
        lines.append(f"📍 Destination: {trip_params.get('destination', 'N/A')}")
        lines.append(f"📅 Travel Dates: {trip_params.get('check_in', 'N/A')} to {trip_params.get('check_out', 'N/A')}")
        lines.append(f"👥 Number of Guests: {trip_params.get('guests', 'N/A')}")
        lines.append("")
        
        # Flight details
        if flight_booking:
            lines.append("-" * 60)
            lines.append("✈️  FLIGHT DETAILS")
            lines.append("-" * 60)
            lines.append(f"Booking Reference: {flight_booking.get('booking_reference', 'N/A')}")
            lines.append(f"Status: {flight_booking.get('status', 'N/A').upper()}")
            lines.append("")
            
            # Outbound flight
            outbound = flight_booking.get('outbound_flight', {})
            lines.append(f"🛫 Outbound Flight: {outbound.get('flight_number', 'N/A')}")
            lines.append(f"   Airline: {outbound.get('airline', 'N/A')}")
            lines.append(f"   Aircraft: {outbound.get('aircraft', 'N/A')}")
            lines.append(f"   Departure: {outbound.get('origin', 'N/A')} ({outbound.get('origin_code', 'N/A')}) at {outbound.get('departure_time', 'N/A')}")
            lines.append(f"   Arrival: {outbound.get('destination', 'N/A')} ({outbound.get('destination_code', 'N/A')}) at {outbound.get('arrival_time', 'N/A')}")
            lines.append(f"   Duration: {outbound.get('duration', 'N/A')}")
            lines.append(f"   Price: ${outbound.get('price', 0):.2f} per person")
            lines.append("")
            
            # Return flight
            return_flight = flight_booking.get('return_flight', {})
            lines.append(f"🛬 Return Flight: {return_flight.get('flight_number', 'N/A')}")
            lines.append(f"   Airline: {return_flight.get('airline', 'N/A')}")
            lines.append(f"   Aircraft: {return_flight.get('aircraft', 'N/A')}")
            lines.append(f"   Departure: {return_flight.get('origin', 'N/A')} ({return_flight.get('origin_code', 'N/A')}) at {return_flight.get('departure_time', 'N/A')}")
            lines.append(f"   Arrival: {return_flight.get('destination', 'N/A')} ({return_flight.get('destination_code', 'N/A')}) at {return_flight.get('arrival_time', 'N/A')}")
            lines.append(f"   Duration: {return_flight.get('duration', 'N/A')}")
            lines.append(f"   Price: ${return_flight.get('price', 0):.2f} per person")
            lines.append("")
            lines.append(f"💰 Total Flight Cost: ${flight_booking.get('total_cost', 0):.2f}")
            lines.append(f"🎒 Baggage: {flight_booking.get('baggage_allowance', 'N/A')}")
            lines.append("")
        
        # Hotel details
        if hotel_booking:
            lines.append("-" * 60)
            lines.append("🏨  HOTEL DETAILS")
            lines.append("-" * 60)
            lines.append(f"Booking Reference: {hotel_booking.get('booking_reference', 'N/A')}")
            lines.append(f"Status: {hotel_booking.get('status', 'N/A').upper()}")
            lines.append("")
            lines.append(f"🏨 Hotel: {hotel_booking.get('hotel_name', 'N/A')}")
            lines.append(f"   Address: {hotel_booking.get('address', 'N/A')}")
            lines.append(f"   Rating: {'⭐' * int(hotel_booking.get('rating', 0))} ({hotel_booking.get('rating', 0)})")
            lines.append(f"   Room Type: {hotel_booking.get('room_type', 'N/A')}")
            lines.append(f"   Check-in: {hotel_booking.get('check_in', 'N/A')}")
            lines.append(f"   Check-out: {hotel_booking.get('check_out', 'N/A')}")
            lines.append(f"   Nights: {hotel_booking.get('nights', 0)}")
            lines.append(f"   Guests: {hotel_booking.get('guests', 0)}")
            lines.append(f"   Price per Night: ${hotel_booking.get('price_per_night', 0):.2f}")
            lines.append("")
            
            amenities = hotel_booking.get('amenities', [])
            if amenities:
                lines.append(f"   ✨ Amenities: {', '.join(amenities)}")
            lines.append("")
            lines.append(f"💰 Total Hotel Cost: ${hotel_booking.get('total_cost', 0):.2f}")
            lines.append(f"📋 Cancellation: {hotel_booking.get('cancellation_policy', 'N/A')}")
            lines.append("")
        
        # Total cost
        lines.append("=" * 60)
        total_cost = 0
        if flight_booking:
            total_cost += flight_booking.get('total_cost', 0)
        if hotel_booking:
            total_cost += hotel_booking.get('total_cost', 0)
        
        lines.append(f"💵  TOTAL TRIP COST: ${total_cost:.2f}")
        lines.append("=" * 60)
        lines.append("")
        lines.append("✅ All bookings confirmed! Have a wonderful trip! 🎉")
        lines.append("")
        
        return "\n".join(lines)
