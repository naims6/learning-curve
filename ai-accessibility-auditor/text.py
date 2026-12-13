from tenacity import (
    retry,
    retry_if_exception_type,
    stop_after_attempt,
    wait_exponential,
)


@retry(
    retry=retry_if_exception_type((TimeoutError, ConnectionError)),
    stop=stop_after_attempt(5),
    wait=wait_exponential(multiplier=2, min=1, max=5),
)
def call_external_service():

    print("Calling API...")

    # Demo failure
    raise TimeoutError("Temporary timeout")


try:
    call_external_service()

except Exception as error:
    print("Request failed:", error)


