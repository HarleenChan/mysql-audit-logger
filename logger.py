import logging
from logging.handlers import RotatingFileHandler

LOG_FILE = "app.log"

handler = RotatingFileHandler(
    LOG_FILE,
    maxBytes=1024 * 10,   # 10 KB (small for testing)
    backupCount=3         # keep last 3 old logs
)

formatter = logging.Formatter(
    "%(asctime)s | %(message)s"
)

handler.setFormatter(formatter)

logger = logging.getLogger("audit_logger")
logger.setLevel(logging.INFO)
logger.addHandler(handler)

MUTATING_QUERIES = {
    "INSERT",
    "UPDATE",
    "DELETE",
    "CREATE",
    "ALTER",
    "DROP",
    "TRUNCATE"
}

def log_query(query: str, user="unknown", env="local"):
    query_type = query.strip().split()[0].upper()

    if query_type in MUTATING_QUERIES:
        logger.info(f"{env} | {user} | {query_type} | {query}")
