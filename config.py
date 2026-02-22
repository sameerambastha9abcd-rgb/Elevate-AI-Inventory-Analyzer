"""
Configuration module for Azure Text Analytics credentials.
Loads credentials from environment variables.
"""
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Azure Text Analytics credentials
AZURE_LANGUAGE_KEY = os.getenv("AZURE_LANGUAGE_KEY")
AZURE_ENDPOINT = os.getenv("AZURE_ENDPOINT")

# Validation
if not AZURE_LANGUAGE_KEY or not AZURE_ENDPOINT:
    raise ValueError(
        "Azure credentials not found. Please set AZURE_LANGUAGE_KEY and AZURE_ENDPOINT "
        "in your .env file. Use .env.example as a template."
    )
