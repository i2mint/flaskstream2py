
# flaskstream2py
stream2py interface for incoming HTTP requests with Flask.

To install:	```pip install flaskstream2py```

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

`reader.read()` gives one chunk at a time, and `None` once the body has ended. The reader must be opened in a request handler, where Flask's `request` is available.

A `StreamBuffer` does not know that the body has ended: it gives the chunks and then waits for more, until you stop it. It keeps the last `maxlen` chunks only: when they come faster than you take them, the oldest are dropped. In a request handler, iterate over the reader itself, as above.
