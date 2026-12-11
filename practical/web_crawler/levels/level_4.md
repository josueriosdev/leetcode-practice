# Level 4: pages that fail

About 10 minutes. Everything from levels 1 to 3 still applies.

`get_urls` can now raise an exception for some URLs. It can be any exception
type, not only `ConnectionError`. These rules apply to both `crawl` and
`crawl_concurrent`.

- If a call raises, call `get_urls` for that URL once more.
- If the second call works, treat the page as normal.
- If the second call also raises, leave the URL out of the result and do not
  follow anything from it. It is never fetched again, even if other pages
  link to it later.
- This includes `start_url`. If it fails twice, the result is `[]`.
- The rest of the crawl carries on, and the function still always finishes.
  An exception from `get_urls` never escapes.

The tests do not combine failures with `max_pages`.

## Example

```python
pages = {"https://ex.com/": ["https://ex.com/broken", "https://ex.com/slow"]}
web = FakeWeb(pages, fail={"https://ex.com/broken"}, flaky={"https://ex.com/slow": 1})
result = crawl("https://ex.com/", web.get_urls)
"https://ex.com/broken" in result    # False
web.fetch_count("https://ex.com/broken")   # 2
"https://ex.com/slow" in result      # True
```
