import os
import pytz
from datetime import datetime
from dotenv import load_dotenv

# Load environment variables from a .env file
load_dotenv()

# --- Timezone and Bot Control ---
TIME_ZONE = pytz.timezone('Asia/Kolkata')
TZ_INFO = datetime.now(TIME_ZONE).tzinfo
RUN_PROCESS = True

# --- Order Tags ---
ENTRY_ORDERTAG = 'SAN_KOTAK_ENT'
EXIT_ORDERTAG = 'SAN_KOTAK_EXT'

# --- API and Trading Objects ---
EXCHANGE = 'nse_fo'
NEO_OBJ = None
TOKEN_MAP = {}
EXPIRY_DATE = None
SPOT_TOKEN = None

# --- Kotak Credentials (loaded from environment variables) ---
CONSUMER_KEY = os.getenv('KOTAK_CONSUMER_KEY')
API_SECRET = os.getenv('KOTAK_API_SECRET')
PASSWORD = os.getenv('KOTAK_PASSWORD')
MOBILE = os.getenv('KOTAK_MOBILE')
MPIN = os.getenv('KOTAK_MPIN')

# --- Trading Parameters (loaded from environment variables) ---
QTY = int(os.getenv('QTY', 1))
SL_LIMIT = int(os.getenv('SL_LIMIT', 1))
EXPIRY_OFFSET = int(os.getenv('EXPIRY_OFFSET', 0))
SL = int(os.getenv('SL', 5))  # in percentage
ORDER_TYPE = os.getenv('ORDER_TYPE', 'MIS')  # NRML
SYMBOL = os.getenv('SYMBOL', 'NIFTY')

# --- Timings (loaded from environment variables) ---
EXIT_TIME = (
    int(os.getenv('EXIT_HOUR', 15)),
    int(os.getenv('EXIT_MINUTE', 30)),
    0
)
ENTRY_TIME = (
    int(os.getenv('ENTRY_HOUR', 9)),
    int(os.getenv('ENTRY_MINUTE', 0)),
    0
)

# --- Validation to ensure credentials are set ---
if not all([CONSUMER_KEY, API_SECRET, PASSWORD, MOBILE, MPIN]):
    raise ValueError("One or more Kotak Neo credentials are not set in the environment variables. Please check your .env file.")