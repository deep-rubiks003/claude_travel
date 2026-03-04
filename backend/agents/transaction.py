"""
Transaction Agent
Processes payments and confirms all reservations end-to-end
"""

import uuid
from typing import Dict, Any, Optional
from datetime import datetime

from agents.base import BaseAgent


class TransactionAgent(BaseAgent):
    """
    The Transaction Agent handles payment processing and final confirmation.
    In MVP: Simulates payment processing. Production: Integrates with payment gateways.
    """

    def __init__(self, session_store):
        super().__init__(name="Transaction", session_store=session_store)

    async def execute(self, session_id: str, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process payment and confirm booking.

        Args:
            session_id: Session identifier
            task_data: Contains payment_info, itinerary

        Returns:
            Dictionary with confirmation details
        """
        payment_info = task_data.get("payment_info", {})
        total_amount = task_data.get("total_amount", 0)

        await self.log_action(session_id, "transaction_started", {
            "amount": total_amount
        })

        # Validate payment info
        is_valid = await self._validate_payment(payment_info)
        if not is_valid:
            return {
                "status": "failed",
                "error": "Invalid payment information"
            }

        # Process payment (mock)
        payment_result = await self._process_payment(payment_info, total_amount)

        if payment_result["success"]:
            # Generate confirmation
            confirmation = await self._generate_confirmation(
                session_id=session_id,
                payment_result=payment_result,
                total_amount=total_amount
            )

            await self.log_action(session_id, "transaction_completed", {
                "confirmation_code": confirmation["confirmation_code"]
            })

            return {
                "status": "confirmed",
                "confirmation": confirmation
            }
        else:
            await self.log_action(session_id, "transaction_failed", {
                "error": payment_result.get("error", "Unknown error")
            })

            return {
                "status": "failed",
                "error": payment_result.get("error", "Payment processing failed")
            }

    async def _validate_payment(self, payment_info: Dict) -> bool:
        """Validate payment information"""
        # In MVP, accept any non-empty payment info
        # Production: Validate card number, expiry, CVV
        required_fields = ["card_number", "expiry", "cvv", "cardholder_name"]

        for field in required_fields:
            if field not in payment_info:
                return False

        # Basic validation
        card_number = payment_info.get("card_number", "").replace(" ", "")
        if len(card_number) < 13 or len(card_number) > 19:
            return False

        return True

    async def _process_payment(
        self,
        payment_info: Dict,
        amount: float
    ) -> Dict[str, Any]:
        """
        Process the payment (mock implementation).
        In production, this would call Stripe, PayPal, etc.
        """
        # Simulate processing delay
        import asyncio
        await asyncio.sleep(0.5)

        # Mock success (95% success rate for demo)
        import random
        if random.random() < 0.95:
            return {
                "success": True,
                "transaction_id": str(uuid.uuid4()),
                "authorization_code": f"AUTH{random.randint(100000, 999999)}",
                "processed_at": datetime.now().isoformat()
            }
        else:
            return {
                "success": False,
                "error": "Payment declined. Please try a different card."
            }

    async def _generate_confirmation(
        self,
        session_id: str,
        payment_result: Dict,
        total_amount: float
    ) -> Dict[str, Any]:
        """Generate booking confirmation"""
        confirmation_code = f"DRIFT-{str(uuid.uuid4())[:8].upper()}"

        return {
            "confirmation_code": confirmation_code,
            "booking_id": str(uuid.uuid4()),
            "transaction_id": payment_result["transaction_id"],
            "authorization_code": payment_result["authorization_code"],
            "total_amount": total_amount,
            "currency": "USD",
            "status": "confirmed",
            "confirmed_at": datetime.now().isoformat(),
            "payment_method": "Credit Card",
            "receipt_url": f"https://drift.travel/receipts/{confirmation_code}"
        }

    async def rollback(self, session_id: str, task_data: Dict[str, Any]) -> bool:
        """
        Rollback transaction if needed (refund processing).
        """
        transaction_id = task_data.get("transaction_id")
        if transaction_id:
            await self.log_action(session_id, "rollback_initiated", {
                "transaction_id": transaction_id
            })
            # In production: Call refund API
            return True
        return False
