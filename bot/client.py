import os

from dotenv import load_dotenv
from binance.client import Client

from bot.logging_config import logger

# Load variables from the .env file
load_dotenv()


def get_client():
    """
    Creates and returns a Binance Futures Testnet client.
    """

    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_SECRET_KEY")

    if not api_key or not api_secret:
        logger.error("API credentials not found.")
        raise ValueError(
            "API credentials not found. Check your .env file."
        )

    client = Client(api_key, api_secret)

    # Redirect Futures requests to the Testnet
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    logger.info("Successfully connected to Binance Futures Testnet.")

    return client
