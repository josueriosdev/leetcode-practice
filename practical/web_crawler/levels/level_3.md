# Level 3: crawl concurrently

About 20 minutes. `crawl` must keep working.

Fetching is slow (the tests add a delay to every `get_urls` call), so fetch
several pages at once.

### `crawl_concurrent(start_url, get_urls, workers=8) -> list[str]`
Returns the same result as `crawl(start_url, get_urls)` from levels 1 and 2
(same host rule, fragments dropped, sorted, no duplicates). It takes no
`max_pages`.

- Run up to `workers` calls to `get_urls` at the same time, and never more.
- Call `get_urls` exactly once per URL, even when many pages link to the same
  URL at the same moment.
- Return once every reachable page is fetched. The function must always
  finish, including for a site of one page with no links.
- The tests check the speed. A 40-page site where each fetch takes 0.05
  seconds must finish in under 1 second with 8 workers. One fetch at a time
  would take 2 seconds.

## Example

```python
pages = {"https://ex.com/": [f"https://ex.com/p{i}" for i in range(1, 40)]}
web = FakeWeb(pages, delay=0.05)
crawl_concurrent("https://ex.com/", web.get_urls, workers=8)
web.max_in_flight()   # between 2 and 8
```
