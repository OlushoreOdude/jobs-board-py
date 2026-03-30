
from src.config import settings
import os
import httpx
from typing import Dict, Any, Optional

RAPID_KEY = settings.API_KEY_RAPID

RAPID_HOST = {
    "jsearch": "jsearch.p.rapidapi.com",
    "arbeitnow": "arbeitnow-free-job-board.p.rapidapi.com",
}



def create_jsearch_options(route_query: Optional[Dict[str, Any]] = {}) -> Dict[str, Any]:
    return {
        "method": str(route_query.get("method", "GET")).upper(),
        "params": {
            "query": route_query.get("query", "Java developer in Texas, USA"),
            "page": str(route_query.get("page", 1)),
            "num_pages": str(route_query.get("num_pages", 1)),
        },
    }




class NfyApiClient:
    def __init__(self):
        self.api_key = RAPID_KEY
        self.base_headers = {
            "Content-Type": "application/json",
            "x-rapidapi-key": self.api_key,
        }
        self.jsearch_base_url = "https://jsearch.p.rapidapi.com"
        self.arbeitnow_base_url = "https://arbeitnow-free-job-board.p.rapidapi.com"

    async def make_request(
        self,
        base_url: str,
        endpoint: str,
        method: str = "GET",
        headers: Optional[Dict[str, str]] = None,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        try:
            async with httpx.AsyncClient(base_url=base_url, timeout=15) as client:
                response = await client.request(
                    method=method,
                    url=endpoint,
                    headers=headers,
                    params=params,
                    json=json_data,
                )

                response.raise_for_status()
                return response.json()
        except httpx.HTTPError as error:
            raise

    async def search_jsearch_api(self, route_obj: Dict[str, Any]):
        headers = {
            **self.base_headers,
            "x-rapidapi-host": RAPID_HOST["jsearch"]
        }
        options = create_jsearch_options(route_obj)
        method = options["method"]
        params = options["params"]

        data_obj = await self.make_request(
            base_url=self.jsearch_base_url,
            endpoint="/search",
            method=method,
            headers=headers,
            params=params,
        )

        return data_obj.get("data", [])

    async def search_arbeitnow_api(self, route_obj: Dict[str, Any]):
        headers = {
            **self.base_headers,
            "x-rapidapi-host": RAPID_HOST["arbeitnow"]
        }
        options = create_jsearch_options(route_obj)
        method = options["method"]
        params = options["params"]

        data_obj = await self.make_request(
            base_url=self.arbeitnow_base_url,
            endpoint="/api/job-board-api",
            method=method,
            headers=headers,
            params=params,
        )

        return data_obj.get("data", [])



