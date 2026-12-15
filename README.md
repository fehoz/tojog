# tojog

tojog grew out of a script I kept copying between projects to handle ip subnet in log files.

tojog: compact log utility for ip subnet (python)

## Docs

- [Usage guide](./USAGE.md)
- [Design notes](./DESIGN.md)
- [Releases](https://github.com/fehoz/tojog/releases)
- [Wiki](https://github.com/fehoz/tojog/wiki)

## Install

```sh
pip install git+https://github.com/fehoz/tojog
```

No runtime dependencies. Tested with Python 3.10+.

## Usage

```sh
python -m tojog input.log
```

Or from code:

```python
from main import run

status = run(["--report", "data.log"])
print(status)
```

Exit status is 0 when every line passes, 1 when something needs attention, 2 on bad input.

## Options

| Flag | What it does |
|---|---|
| `--report json` | print findings as one JSON object per line |
| `--quiet` | print nothing, only set the exit code |
| `--strict` | fail on the first problem instead of collecting all of them |

## Why

Most projects meet this problem only at the edges, which is why it is easy to get wrong: trace IDs may be hex, UUIDs or base64 depending on the tracer, and multi-line stack traces break line-oriented tools.

## Edge cases it handles

- Timestamps come in several formats in the same file once services are mixed.
- Time zones are often implied rather than written.
- Log rotation can split one event across two files.
- ANSI colour codes end up in files when a TTY is detected wrongly.

## FAQ

**Why not use a bigger library?**
Use one if you already depend on it. This is for scripts and CI jobs where a single file is easier to audit.

**Can it run in CI?**
Yes. The exit codes are the contract; `--report json` gives machine-readable details.

**Is the output stable?**
Yes. Findings are sorted, so two runs over the same input produce identical output.

**What about very large inputs?**
It streams lines where the format allows, so memory stays roughly flat.


## Contributing

Small pull requests with a test case are welcome.

## Background

Trace IDs may be hex, UUIDs or base64 depending on the tracer. Multi-line stack traces break line-oriented tools. Timestamps come in several formats in the same file once services are mixed. Time zones are often implied rather than written. Log rotation can split one event across two files. ANSI colour codes end up in files when a TTY is detected wrongly.

## Example report

```
tojog: line 1: fix - trace IDs may be hex, UUIDs or base64 depending on the trace
tojog: line 2: fix - multi-line stack traces break line-oriented tools
tojog: line 3: warn - timestamps come in several formats in the same file once ser
tojog: line 4: fix - time zones are often implied rather than written
tojog: line 5: ok - log rotation can split one event across two files
tojog: line 6: warn - ANSI colour codes end up in files when a TTY is detected wro
tojog: line 7: ok - trace IDs may be hex, UUIDs or base64 depending on the trace
tojog: line 8: ok - multi-line stack traces break line-oriented tools
```

## Testing

The test suite feeds each edge case above through the main.py entry point and compares the report byte for byte with a stored expectation. Add a fixture and an expected report for every bug you fix.

## Design choices

Defaults are strict; flags relax them. The parser never guesses silently; it reports ambiguity. Findings are sorted so output is stable.

## Changelog

- unreleased: initial version.
