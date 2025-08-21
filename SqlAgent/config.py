import os
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Database Configuration
DB_PATH = Path(__file__).parent / "data" / "sample.db"
DB_URI = f"sqlite:///{DB_PATH}"

# API Configuration
GOOGLE_API_KEY = os.getenv('GOOGLE_API_KEY')

# Model Configuration
MODEL_NAME = "gemini-1.5-flash"
TEMPERATURE = 0

# Query Configuration
DEFAULT_LIMIT = 10
MAX_DISPLAY_ROWS = 20
