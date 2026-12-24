# About this build

This documentation was built on **2026-12-24 10:11 UTC** from commit 6257d00 on branch master, for **flaskstream2py 0.1.8** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.8) is behind the latest release on PyPI (0.1.9): `pip install flaskstream2py` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 6257d007e5b6d176a194bc9ea3f22dee779a5f30 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/flaskstream2py |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/flaskstream2py                                                         |
| Run          | 51562726567                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 6257d007e5b6d176a194bc9ea3f22dee779a5f30 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                             |
|---------------|-----------------------------|
| theme         | auto (Sphinx theme shibuya) |
| accent        | #3b6600                     |
| api_generator | autosummary                 |
| ignore        | tests/, scrap/, examples/   |
| agent_outputs | true                        |
| aggregates    | md                          |
| ai_artifacts  | true                        |

## Package on PyPI

Latest release: 0.1.9, newer than the documented version (0.1.8).

## Reproduce

```bash
git clone https://github.com/i2mint/flaskstream2py && cd flaskstream2py
git checkout 6257d007e5b6d176a194bc9ea3f22dee779a5f30
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
