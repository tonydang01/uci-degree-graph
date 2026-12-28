import httpx

class AnteaterAPIError(Exception):
    pass

class AnteaterClient():
    
    def __init__(self, base_url: str, api_key: str | None = None, timeout: float = 10.0):
        self._http = httpx.Client(base_url=base_url, timeout=timeout)

    def _get(self, path: str, params: dict | None = None):
        response = self._http.get(path, params=params)    
        response.raise_for_status()

        body = response.json()
        if not body["ok"]:
            raise AnteaterAPIError(f"{path}: {body.get('message')}")

        return body["data"]

    def list_major(self) -> list[dict]:
        return self._get("/programs/majors")

    def get_major(self, program_id: str, catalog_year: str | None = None) -> dict:
        params = {"programId": program_id}
        if catalog_year:
            params["catalogYear"] = catalog_year
        return self._get("/programs/major", params)
