from datetime import datetime, timedelta

from litestar import Litestar, get
from priceapi.api import duys_strategy


@get("/get_price")
async def get_price() -> str:
    begin_time = datetime.now()

    try:
        query_time = begin_time - timedelta(
            seconds=begin_time.second + 1, microseconds=begin_time.microsecond
        )
        result = duys_strategy(end_time=query_time)
        message = f"""
			Time: {datetime.now().strftime("%H:%M:%S.%f")}
			Frame: {result["time"]}
			Closed price: {result["price"]}
			Coef: {result["coef"]}
		"""
    except:
        message = "Failed to retrieve information from Binance\n"

    end_time = datetime.now() - begin_time
    message += f"Latency: {end_time.seconds}.{end_time.microseconds}"

    return message


app = Litestar(route_handlers=[get_price])
