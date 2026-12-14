
import os
import stripe

# Configure Stripe using an environment variable
stripe.api_key = os.environ["STRIPE_SECRET_KEY"]


def create_payment(amount, currency="inr"):
    try:
        payment_intent = stripe.PaymentIntent.create(
            amount=amount,  # Amount in smallest currency unit
            currency=currency,
            automatic_payment_methods={"enabled": True}
        )

        return {
            "payment_id": payment_intent.id,
            "client_secret": payment_intent.client_secret,
            "status": payment_intent.status
        }

    except stripe.StripeError as error:
        return {"error": str(error)}


if __name__ == "__main__":
    result = create_payment(50000)
    print(result)


#magicmock

from unittest.mock import patch, MagicMock
from payment import create_payment


@patch("payment.stripe.PaymentIntent.create")
def test_create_payment(mock_create):

    # Simulate Stripe response
    fake_response = MagicMock()
    fake_response.id = "pi_test123"
    fake_response.client_secret = "secret_test123"
    fake_response.status = "requires_payment_method"

    mock_create.return_value = fake_response

    result = create_payment(50000)

    print(result)

    # Verify Stripe was called correctly
    mock_create.assert_called_once_with(
        amount=50000,
        currency="inr",
        automatic_payment_methods={"enabled": True}
    )


test_create_payment()

Create a Stripe/paypal account and obtain your test API secret key from the Stripe Dashboard.
Use test keys, not live keys, while developing.
- We did not contact Stripe.
- We did not transfer any money.
- We simulated Stripe's response using MagicMock.
- We verified that our application called Stripe with the correct arguments.
