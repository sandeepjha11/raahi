import streamlit as st
import threading
import time
import logging
from collections import deque

# Import your bot modules
import kotak_trader
import config
from logger import logger

# --- State Management ---
if 'bot_thread' not in st.session_state:
    st.session_state.bot_thread = None
if 'bot_status' not in st.session_state:
    st.session_state.bot_status = "Stopped"
if 'log_messages' not in st.session_state:
    # Use a deque for efficient appending and to limit the number of log lines stored
    st.session_state.log_messages = deque(maxlen=1000)

# --- Custom Log Handler for Streamlit ---
class StreamlitLogHandler(logging.Handler):
    """A logging handler that sends records to a Streamlit session_state list."""
    def __init__(self, log_list):
        super().__init__()
        self.log_list = log_list

    def emit(self, record):
        log_entry = self.format(record)
        self.log_list.append(log_entry)

# --- Attach custom handler to the logger ---
# This check ensures we only add the handler once, even on Streamlit reruns.
if not any(isinstance(h, StreamlitLogHandler) for h in logger.handlers):
    streamlit_handler = StreamlitLogHandler(st.session_state.log_messages)
    formatter = logging.Formatter(
        fmt="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%H:%M:%S"
    )
    streamlit_handler.setFormatter(formatter)
    logger.addHandler(streamlit_handler)

# --- Bot Control Functions ---
def start_bot():
    """Starts the trading bot in a background thread."""
    if st.session_state.bot_status != "Running":
        logger.info("Attempting to start the trading bot...")
        kotak_config.RUN_PROCESS = True
        thread = threading.Thread(target=kotak_trader.start_trading_session, daemon=True)
        st.session_state.bot_thread = thread
        thread.start()
        st.session_state.bot_status = "Running"
        logger.info("Bot thread started.")
    else:
        st.warning("Bot is already running.")

def stop_bot():
    """Stops the trading bot gracefully."""
    if st.session_state.bot_status == "Running":
        logger.info("Attempting to stop the trading bot...")
        kotak_config.RUN_PROCESS = False
        st.session_state.bot_status = "Stopping..."
        # The bot's loops will see RUN_PROCESS is False and exit.
    else:
        st.warning("Bot is not currently running.")

# --- UI Layout ---
st.set_page_config(layout="wide")
st.title("Kotak Neo Trading Bot Dashboard")

# --- Control Buttons ---
col1, col2, _ = st.columns([1, 1, 5])
with col1:
    if st.button("▶️ Start Trading", use_container_width=True):
        start_bot()
        st.rerun()

with col2:
    if st.button("⏹️ Stop Trading", use_container_width=True):
        stop_bot()
        st.rerun()

# --- Status and Logs Display ---
st.header("Status and Logs")

# Check thread status and update the UI accordingly
if st.session_state.bot_status == "Running" and (st.session_state.bot_thread is None or not st.session_state.bot_thread.is_alive()):
    st.session_state.bot_status = "Stopped"
    logger.warning("Bot thread is no longer alive. Status set to 'Stopped'.")
    st.rerun()
elif st.session_state.bot_status == "Stopping..." and (st.session_state.bot_thread is None or not st.session_state.bot_thread.is_alive()):
    st.session_state.bot_status = "Stopped"
    logger.info("Bot has been successfully stopped.")
    st.rerun()

# Display the current status
st.metric("Bot Status", st.session_state.bot_status)

# Display the logs in a text area, with the most recent logs at the top
log_container = st.empty()
log_text = "\n".join(list(st.session_state.log_messages)[::-1])
log_container.text_area("Live Logs", log_text, height=400, key="log_area_display")

# --- Auto-refresh mechanism to keep the dashboard live ---
if st.session_state.bot_status in ["Running", "Stopping..."]:
    time.sleep(2) # Refresh every 2 seconds to update logs and status
    st.rerun()