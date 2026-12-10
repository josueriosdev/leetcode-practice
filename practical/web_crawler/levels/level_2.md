# Level 2: fragments and a page limit

About 10 minutes. Everything from level 1 still applies.

### Fragments
Drop the `#fragment` from every URL before doing anything else with it.
`https://ex.com/a#top` and `https://ex.com/a` are the same page. It is
fetched once, using the URL without the fragment, and appears once in the
result without the fragment. Query strings are not fragments, so
`https://ex.com/a?p=2` is a different page from `https://ex.com/a`.

Removing the fragment is the only cleanup. Otherwise URLs are fetched,
compared and returned exactly as written (`https://ex.com` and
`https://ex.com/` are different pages).

### `crawl(start_url, get_urls, max_pages=None) -> list[str]`
With `max_pages` set, fetch at most `max_pages` pages and return exactly the
pages you fetched (still sorted). Visit pages nearest to `start_url` first,
so every page one link away comes before any page two links away, and so on.
With `max_pages=None` there is no limit.

The result never contains a page that was not fetched. When the limit cuts
partway through one distance, any of those pages may be chosen. The tests
avoid that case.

## Example

```python
web = FakeWeb({
    "https://ex.com/":  ["https://ex.com/a#intro", "https://ex.com/b"],
    "https://ex.com/a": ["https://ex.com/a#more", "https://ex.com/c"],
    "https://ex.com/b": ["https://ex.com/d"],
})
crawl("https://ex.com/", web.get_urls)
# ["https://ex.com/", "https://ex.com/a", "https://ex.com/b",
#  "https://ex.com/c", "https://ex.com/d"]
crawl("https://ex.com/", web.get_urls, max_pages=3)
# ["https://ex.com/", "https://ex.com/a", "https://ex.com/b"]
```

The same site, by distance from the start.

```
distance 0    distance 1               distance 2
ex.com/  -->  ex.com/a  (via #intro)  -->  ex.com/c
         -->  ex.com/b                -->  ex.com/d

ex.com/a#more is ex.com/a again, so it adds nothing.
max_pages=3 fetches distances 0 and 1, which is /, /a and /b.
```
