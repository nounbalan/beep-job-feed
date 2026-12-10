# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.

From the project root, install the test dependency, run the suite, and start the API.

```sh
python -m pip install pytest
python -m pytest -q
python -m jobfeed.api
```

In a second terminal, try the example request.

```sh
curl "http://127.0.0.1:8000/jobs?city=Pune&q=analyst"
```

`GET /jobs` returns deduplicated fresher postings as JSON, newest first.
`city` matches a normalized city exactly and `q` matches part of a title.
Both filters ignore case. Requests with no matches return `[]`.
The API uses the Python standard library. For hosting, set `HOST=0.0.0.0`
and use the port supplied by the host in `PORT`.
