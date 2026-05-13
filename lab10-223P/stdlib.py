import os
import sys
import re
import statistics
from datetime import datetime
import timeit
import logging as py_logging
from string import Template
from decimal import Decimal, getcontext

def get_current_directory():
    return os.getcwd()

def list_python_files(directory):
    return [f for f in os.listdir(directory) if f.endswith('.py')]

def get_command_line_args():
    return sys.argv

def find_numbers(text):
    return re.findall(r'\d+\.?\d*', text)

def calculate_statistics(my_list):
    if not my_list:
        return {"mean": None, "median": None, "variance": None}
    
    return {
        "mean": statistics.mean(my_list),
        "median": statistics.median(my_list),
        "variance": statistics.variance(my_list) if len(my_list) > 1 else 0
    }

def get_current_datetime():
    return datetime.now().strftime("%H:%M:%S %m-%d-%Y")

def measure_execution_time(code, number=10000):
    return timeit.timeit(code, number=number)

def logging(message, level, filename="logging.txt"):
    import logging as py_logging

    logger = py_logging.getLogger("custom_logger")
    logger.setLevel(py_logging.DEBUG)

    # Remove old handlers AND close them properly
    if logger.hasHandlers():
        for h in logger.handlers:
            h.close()
        logger.handlers.clear()

    handler = py_logging.FileHandler(filename)
    formatter = py_logging.Formatter('%(levelname)s: %(message)s')
    handler.setFormatter(formatter)

    logger.addHandler(handler)

    level = level.lower()
    if level == "debug":
        logger.debug(message)
    elif level == "info":
        logger.info(message)
    elif level == "warning":
        logger.warning(message)
    elif level == "error":
        logger.error(message)
    elif level == "critical":
        logger.critical(message)
    else:
        logger.info(message)

    handler.close()
    logger.removeHandler(handler)

def text_template(template_text, custom_delimiter="$", **kwargs):
    class CustomTemplate(Template):
        delimiter = custom_delimiter

    t = CustomTemplate(template_text)
    return t.safe_substitute(**kwargs)

def decimal_precision(*decimals, precision=4):
    getcontext().prec = precision

    result = Decimal(1)
    for num in decimals:
        result *= Decimal(str(num))

    return result