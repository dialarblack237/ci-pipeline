# Architecture

`textstats` is deliberately tiny so the pipeline is the focus.

- `src/textstats/core.py`: pure functions (`tokenize`, `top_words`, `analyze`), standard library only.
- `src/textstats/__main__.py`: CLI that reads a file or stdin and prints JSON.
- `tests/`: pytest unit tests for the library and CLI.

## Pipeline

```
push / PR --> lint --> test (py3.10-3.13 matrix) --> docker (build, smoke test, save image)
                          |                                 |
                    coverage.xml artifact             docker-image artifact
```

Each job is a separate runner. `test` and `docker` use `needs` so a lint failure stops the run early. Details per stage are in the README.
