# Web crawler

| Reported at | Anthropic (phone screen and onsite), OpenAI ("multithreaded web crawler"). Candidate reports describe a working single-threaded version first, then a concurrent one. |
|---|---|
| Years | 2025 to 2026. |
| Level seen | Not stated in any report (Anthropic phone screen and onsite, OpenAI) |
| Time | About 50 minutes, 4 levels. |

Write a crawler that starts at one URL and finds every page it can reach on
the same site. You never touch the real internet. A fake web in `fake_web.py`
answers "which links are on this page?". Later levels add dropping `#fragments`,
a page limit, a concurrent version, and pages that fail.

## How to work it

```bash
./lc.py practical web_crawler      # runs levels in order, stops at the first failing one
./lc.py practical web_crawler 3    # run only level 3
```

Open `levels/level_N.md` only when the runner sends you there. Write
everything in `solution.py`. **Do not edit `fake_web.py`**. It is the
"given" code, like the helper an interviewer hands you. Read it, though.

`get_urls(url)` is the only way to see a page. It returns the absolute URLs
linked from that page. Unknown pages return an empty list.

## Helpful to know

- Python tools that help here are `collections.deque`, `urllib.parse` (`urlparse`, `urldefrag`),
  `concurrent.futures`, `threading` and `queue`.
- Fetching is the slow part. Count how many times you call `get_urls`, and
  for which URLs. The tests do.
- In the concurrent level, how does the crawler know it is finished, as
  opposed to there being no work for a moment while fetches are still running?
- Which pieces of state does more than one thread touch? What happens if two
  threads find the same new link at the same moment?
- An exception raised inside a worker thread does not reach the main thread
  by itself.
- Sites can be deep. Python's default recursion limit is 1000.

## Resources

- Python docs for [urllib.parse](https://docs.python.org/3/library/urllib.parse.html), [concurrent.futures](https://docs.python.org/3/library/concurrent.futures.html), [threading](https://docs.python.org/3/library/threading.html), [queue](https://docs.python.org/3/library/queue.html)
- Reported in [Anthropic coding questions (linkjob.ai)](https://www.linkjob.ai/interview-questions/anthropic-coding-interview/), [OpenAI coding questions (hellointerview.com)](https://www.hellointerview.com/blog/openai-coding-questions)

<details>
<summary>Topics this covers (open after you try it)</summary>

- BFS over links
- URL parsing and normalization (`urllib.parse`)
- visited sets
- thread pools and futures
- shared state and locks
- knowing when concurrent work is finished
- retries
</details>

## Notes



## Follow-ups (after all levels pass)

Talk through these out loud, as you would with an interviewer.

1. Threads or processes or asyncio for this job? Why?
2. How would you add politeness, meaning at most N requests per second to one host?
3. How would you crawl a billion pages across many machines? What does the "seen" set become?
4. A page links to an infinite calendar (`/day/1`, `/day/2`, ...). How do you avoid crawling forever?
