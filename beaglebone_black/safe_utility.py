
from functools import wraps
import logging

logger = logging.getLogger("safe_utility")

"""It's nice here to see a decorator decorate real code. What's happening here?
In the try block it calls the methods that try to run the setup movement code. If they fail,
it returns here and shows the particular error."""


def safe_method(being_wrapped):
    @wraps(being_wrapped)
    def wrapping(*args, **kwargs):
        try:
            return being_wrapped(*args, **kwargs) # this method/function is called here and if any errors it goes into the rest of the wrapping func

        except RuntimeError as e:
            logger.error(f"Runtime error in {being_wrapped.__name__}:"
                         f"Did you try using GPIO or PWM before setting up? Here are the Details: {e}")

        except OSError as e:
            if "Device or resource busy" in str(e):
                logger.error(f"OS error in {being_wrapped.__name__}: {e} The pin is already in use.")

            elif "Remote I/O error" in str(e):
                logger.error(f"OS error in {being_wrapped.__name__}: Hardware Communication failed: {e}")

            else:
                logger.error(f"Os error in {being_wrapped.__name__} : {e}")

        except ValueError as e:
            logger.error(f"Value error in {being_wrapped.__name__}: {e}")

        except Exception as e:
            logger.error(f"Unknown error in {being_wrapped.__name__}: {e}")

        return None # chat mentions something about rethrow and re-raising(add a flag rethrow=True) ask later about it

    return wrapping
