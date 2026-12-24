> built 2026-12-24 10:11 UTC from 6257d00 (master) · flaskstream2py 0.1.8. Details: build_info.json

# index.html.md

# flaskstream2py

stream2py interface for incoming HTTP requests with Flask.

To install:	`pip install flaskstream2py`

## Purpose

This WIP library is intended to provide tools for a server or controller receiving data streams from an edge device over HTTP. This will enable consumers written for a stream2py interface to read streaming data from networked devices.

## Use

```python
from flask import Flask
from flaskstream2py import FlaskRequestReader

app = Flask(__name__)


@app.route("/", methods=["POST"])
def handle_stream():
    with FlaskRequestReader(chk_size=2048) as reader:
        for chunk in reader:  # bytes, to the end of the request body
            print(len(chunk))
    return "done"
```

`reader.read()` gives one chunk at a time, and `None` once the body has ended. The reader must be opened in a request handler, where Flask’s `request` is available.

A `StreamBuffer` does not know that the body has ended: it gives the chunks and then waits for more, until you stop it. It keeps the last `maxlen` chunks only: when they come faster than you take them, the oldest are dropped. In a request handler, iterate over the reader itself, as above.


# api.html.md

# API reference

| [`flaskstream2py`](_autosummary/flaskstream2py.html.md#module-flaskstream2py)   | Exports FlaskRequestReader   |
|-----------------------------------------------------------------------------------------|------------------------------|


# _autosummary/flaskstream2py.html.md

# flaskstream2py

Exports FlaskRequestReader

### Modules

| [`flask_request_reader`](_autosummary/flaskstream2py.flask_request_reader.html.md#module-flaskstream2py.flask_request_reader)   | FlaskRequest Source   |
|--------------------------------------------------------------------------------------------------------------------|-----------------------|


# _autosummary/flaskstream2py.flask_request_reader.html.md

# flaskstream2py.flask_request_reader

FlaskRequest Source

### Classes

| [`FlaskRequestReader`](_autosummary/flaskstream2py.flask_request_reader.html.md#flaskstream2py.flask_request_reader.FlaskRequestReader)([chk_size])   | A source reader that reads from an incoming HTTP request using Flask.   |
|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------|

### *class* flaskstream2py.flask_request_reader.FlaskRequestReader(chk_size=2048)

Bases: `SourceReader`

A source reader that reads from an incoming HTTP request using Flask.
Must be instantiated from a Flask request handler function to ensure
that the flask.request context is available.

```pycon
>>> from flask import Flask
>>> from flaskstream2py.flask_request_reader import FlaskRequestReader
>>> app = Flask(__name__)
```

```pycon
>>> def toy_callback(b: bytes, n_bytes_to_show=5):
...     print(f"Read {len(b)} bytes. First {n_bytes_to_show}: {b[:n_bytes_to_show]}")
```

```pycon
>>> @app.route('/', methods=['POST'])
... def handle_stream():
...     with FlaskRequestReader(chk_size=8) as reader:
...         for chk in reader:
...             toy_callback(chk)
...     return 'done'
```

```pycon
>>> response = app.test_client().post('/', data=b'hello world')
Read 8 bytes. First 5: b'hello'
Read 3 bytes. First 5: b'rld'
```

#### close()

Close and clean up source reader.
Will be called when StreamBuffer stops or if an exception is raised during read and append
loop.

#### *property* info *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)*

Returns the \_\_init_\_ arguments for the instance.

* **Returns:**
  dict

#### key(data)

Where the data starts in the request body, so that keys follow the order of arrival.

* **Parameters:**
  **data** – what `read` returned (a slice or a copy of it as plain bytes does not
  know where it came from)
* **Returns:**
  number of bytes of the body that came before

#### open()

Set up source to be read and set some source info affected by open time like the time of
open. Will be called in StreamBuffer immediately before first read.

#### read()

Reads raw bytes if the request body is not finished yet.

* **Returns:**
  bytes, or None if the request body has finished. A `StreamBuffer` takes
  None to mean “nothing yet”, so it goes on until it is stopped: to read just
  the body, iterate over the reader itself.


# about-this-build.html.md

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


