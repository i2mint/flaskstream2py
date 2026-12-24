# flaskstream2py.flask_request_reader

FlaskRequest Source

### Classes

| [`FlaskRequestReader`](#flaskstream2py.flask_request_reader.FlaskRequestReader)([chk_size])   | A source reader that reads from an incoming HTTP request using Flask.   |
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
