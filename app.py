import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

def add(a, b):
    result = a + b
    logger.info(f"add({a}, {b}) = {result}")
    return result

def subtract(a, b):
    result = a - b
    logger.info(f"subtract({a}, {b}) = {result}")
    return result

if __name__ == "__main__":
    logger.info("App started")
    print(add(5, 3))
    print(subtract(10, 4))