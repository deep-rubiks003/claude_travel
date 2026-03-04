"""
Document Generator Service
Generates tickets, invoices, and PDFs for bookings
"""

import base64
from typing import Dict, Any, List
from datetime import datetime


class DocumentGenerator:
    """
    Generates travel documents including tickets, invoices, and confirmation PDFs.
    In MVP: Returns JSON representations. Production: Generates actual PDFs.
    """

    def __init__(self):
        self.company_info = {
            "name": "Drift Travel",
            "address": "123 Innovation Drive, Tech City, TC 12345",
            "email": "support@drift.travel",
            "phone": "+1-555-DRIFT-NOW"
        }

    def generate_ticket(
        self,
        ticket_type: str,
        details: Dict[str, Any],
        confirmation_code: str
    ) -> Dict[str, Any]:
        """Generate a ticket document"""

        ticket = {
            "document_type": "ticket",
            "ticket_type": ticket_type,
            "confirmation_code": confirmation_code,
            "generated_at": datetime.now().isoformat(),
            "qr_code": self._generate_qr_code(confirmation_code),
            "barcode": self._generate_barcode(confirmation_code),
            "details": details,
            "terms": "This ticket is non-transferable. Please arrive 30 minutes before departure."
        }

        return ticket

    def generate_invoice(
        self,
        booking_id: str,
        customer_name: str,
        items: List[Dict[str, Any]],
        total_amount: float
    ) -> Dict[str, Any]:
        """Generate an invoice document"""

        invoice = {
            "document_type": "invoice",
            "invoice_number": f"INV-{booking_id[:10].upper()}",
            "booking_id": booking_id,
            "issued_date": datetime.now().strftime("%Y-%m-%d"),
            "due_date": datetime.now().strftime("%Y-%m-%d"),
            "bill_to": {
                "name": customer_name,
            },
            "bill_from": self.company_info,
            "line_items": items,
            "subtotal": total_amount,
            "tax": total_amount * 0.1,
            "total": total_amount * 1.1,
            "currency": "USD",
            "payment_status": "paid",
            "notes": "Thank you for booking with Drift Travel!"
        }

        return invoice

    def generate_confirmation_package(
        self,
        booking: Dict[str, Any],
        itinerary: Any,
        tickets: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """Generate the complete confirmation package"""

        package = {
            "document_type": "confirmation_package",
            "package_id": f"PKG-{booking.get('booking_id', 'unknown')[:8].upper()}",
            "generated_at": datetime.now().isoformat(),
            "confirmation_code": booking.get("confirmation_code"),
            "booking_details": {
                "booking_id": booking.get("booking_id"),
                "status": booking.get("status"),
                "booked_at": booking.get("booked_at")
            },
            "itinerary_summary": {
                "destination": itinerary.destination,
                "duration_days": itinerary.duration_days,
                "travelers": itinerary.travelers,
                "total_cost": itinerary.total_estimated_cost
            },
            "tickets": tickets,
            "important_info": {
                "check_in_instructions": "Please check in online 24 hours before your flight.",
                "cancellation_policy": "Free cancellation up to 48 hours before departure.",
                "support_contact": self.company_info["email"]
            },
            "download_links": {
                "full_package_pdf": f"https://drift.travel/downloads/{booking.get('confirmation_code')}/full-package.pdf",
                "itinerary_pdf": f"https://drift.travel/downloads/{booking.get('confirmation_code')}/itinerary.pdf",
                "tickets_pdf": f"https://drift.travel/downloads/{booking.get('confirmation_code')}/tickets.pdf"
            }
        }

        return package

    def _generate_qr_code(self, data: str) -> str:
        """Generate a mock QR code (base64 placeholder)"""
        # In production, use a library like qrcode to generate actual QR codes
        return f"data:image/png;base64,MOCK_QR_CODE_FOR_{data}"

    def _generate_barcode(self, data: str) -> str:
        """Generate a mock barcode"""
        # In production, use a library like python-barcode
        return f"MOCK_BARCODE_{data.replace('-', '')}"

    def generate_boarding_pass(
        self,
        flight: Dict[str, Any],
        passenger_name: str,
        seat: str,
        gate: str
    ) -> Dict[str, Any]:
        """Generate a boarding pass document"""

        return {
            "document_type": "boarding_pass",
            "passenger_name": passenger_name,
            "flight_number": flight.get("flight_number"),
            "airline": flight.get("airline"),
            "departure": {
                "airport": flight.get("departure_airport"),
                "time": flight.get("departure_time"),
                "terminal": "1",
                "gate": gate
            },
            "arrival": {
                "airport": flight.get("arrival_airport"),
                "time": flight.get("arrival_time")
            },
            "seat": seat,
            "boarding_time": "30 minutes before departure",
            "boarding_group": "B",
            "qr_code": self._generate_qr_code(flight.get("flight_number", ""))
        }

    def generate_voucher(
        self,
        service_type: str,
        service_name: str,
        provider: str,
        value: float
    ) -> Dict[str, Any]:
        """Generate a service voucher (hotel, activity, etc.)"""

        return {
            "document_type": "voucher",
            "voucher_id": f"VCH-{datetime.now().strftime('%Y%m%d%H%M%S')}",
            "service_type": service_type,
            "service_name": service_name,
            "provider": provider,
            "value": value,
            "currency": "USD",
            "valid_until": "2026-12-31",
            "redemption_instructions": f"Present this voucher to {provider} at the time of service.",
            "qr_code": self._generate_qr_code(service_name)
        }
