# Backend notes
- City aliases missed mixed-case input. Alias lookup now ignores case.
- Experience ranges used the last number, excluding eligible freshers. The minimum now determines eligibility.
- Case differences split duplicate posts. Company, title, and normalized city now identify each post, keeping the first.
- Search reuses feed cleaning and eligibility, applies optional city and title filters, and sorts by posting date, newest first.
- GET /jobs serves the search results as JSON using the Python standard library.
- No starter files, tests, or source data were discarded.
