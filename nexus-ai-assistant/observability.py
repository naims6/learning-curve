import json
import logging

logging.basicConfig(
    level=logging.INFO, format=("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
)


logger = logging.getLogger("nexus")


def log_request(report: dict):
    logger.info("REQUEST_METRICS %s", json.dumps(report))
