# Level 1: crawl one site

About 10 minutes.

### `crawl(start_url, get_urls) -> list[str]`
Return every URL reachable from `start_url` by following links, keeping only
URLs whose hostname is the same as `start_url`'s (the `hostname` from
`urllib.parse.urlparse`). The result includes `start_url`, is sorted, and has
no duplicates. Only the hostname is compared, so `http://ex.com/x`,
`https://EX.com/y` and `https://ex.com:8443/z` are all on the same host as
`https://ex.com/`. A site can be thousands of links deep.

- `get_urls(url)` returns the absolute URLs linked from `url`.
- Call `get_urls` exactly once for each URL in the result, and never for a
  URL on another host. A subdomain such as `blog.example.com` is another host.
- Pages can link to themselves and to each other in cycles.
- A URL that is linked but has no links of its own is still in the result.

## Example

```python
from fake_web import FakeWeb

web = FakeWeb({
    "https://ex.com/":  ["https://ex.com/a", "https://other.com/"],
    "https://ex.com/a": ["https://ex.com/", "https://ex.com/b"],
})
crawl("https://ex.com/", web.get_urls)
# ["https://ex.com/", "https://ex.com/a", "https://ex.com/b"]
web.fetch_count("https://other.com/")   # 0
```
