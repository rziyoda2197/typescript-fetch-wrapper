from typing import TypeVar, Generic
import requests

T = TypeVar('T')

class FetchWrapper(Generic[T]):
    def __init__(self, url: str):
        self.url = url

    def get(self) -> T:
        response = requests.get(self.url)
        response.raise_for_status()
        return response.json()

    def post(self, data: T) -> T:
        response = requests.post(self.url, json=data)
        response.raise_for_status()
        return response.json()

    def put(self, data: T) -> T:
        response = requests.put(self.url, json=data)
        response.raise_for_status()
        return response.json()

    def delete(self) -> None:
        response = requests.delete(self.url)
        response.raise_for_status()
```

```python
# Misol
fetch_wrapper = FetchWrapper[str]("https://jsonplaceholder.typicode.com/posts")
print(fetch_wrapper.get())

fetch_wrapper = FetchWrapper[int]("https://jsonplaceholder.typicode.com/posts")
print(fetch_wrapper.get())
