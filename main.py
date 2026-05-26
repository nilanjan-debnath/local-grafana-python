import asyncio
import logging
import time
import aiohttp

# 1. Configure the logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger("AsyncAPIScript")

async def fetch_data(session: aiohttp.ClientSession, url: str, item_id: int):
    """
    Asynchronously fetches data from a given URL using the provided session.
    """
    logger.info(f"Task {item_id} | Starting request to {url}")
    start_time = time.perf_counter()
    
    try:
        async with session.get(url) as response:
            response.raise_for_status() # Raise an exception for bad status codes
            data = await response.json()
            
            elapsed_time = time.perf_counter() - start_time
            logger.info(f"Task {item_id} | Success | Took {elapsed_time:.3f}s | Title: '{data.get('title')}'")
            return data
            
    except aiohttp.ClientError as e:
        logger.error(f"Task {item_id} | Failed with network error: {e}")
        return None
    except Exception as e:
        logger.error(f"Task {item_id} | Unexpected error occurred: {e}")
        return None

async def main():
    logger.info("Initializing async API calls...")
    
    # We are using JSONPlaceholder, a free fake API for testing
    base_url = "https://jsonplaceholder.typicode.com/todos"
    
    # Prepare our parameters (Let's fetch 5 different items)
    items_to_fetch = [1, 2, 3, 4, 5]
    
    # 2. Open a single ClientSession for all requests (Best Practice)
    async with aiohttp.ClientSession() as session:
        # Create a list of async tasks
        tasks = [
            fetch_data(session, f"{base_url}/{item_id}", item_id) 
            for item_id in items_to_fetch
        ]
        
        # 3. Execute all tasks concurrently using asyncio.gather
        logger.info(f"Dispatching {len(tasks)} concurrent tasks...")
        results = await asyncio.gather(*tasks)
        
    # Filter out any failed requests that returned None
    successful_results = [res for res in results if res is not None]
    logger.info(f"Script finished. Successfully fetched {len(successful_results)}/{len(tasks)} items.")

if __name__ == "__main__":
    # Execute the main async event loop
    asyncio.run(main())