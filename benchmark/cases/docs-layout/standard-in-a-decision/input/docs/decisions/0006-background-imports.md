# 0006: Run imports in the background

Status: accepted, 2026-02-11

An import of 20,000 rows took longer than the 60 seconds a request may last. We run imports in a worker, and the page
shows the progress. We considered splitting the file in the browser, which fails when the person closes the page.
