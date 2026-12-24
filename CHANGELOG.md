# Changelog

## 0.1.9

- `FlaskRequestReader.read()` returns `None` at the end of the request body. Before, it raised `StopIteration`, which made `for chunk in reader` end in an error. A loop that waited for the exception must now test for `None`, or iterate over the reader.
- Iterating over the reader ends with the request body.
- A `StreamBuffer` over the reader gives the chunks and then waits for more, until it is stopped (as ever, it drops the oldest chunks beyond its `maxlen`). Before, the exception ended its thread, and with it a loop over the buffer. In a request handler, iterate over the reader itself.
- `FlaskRequestReader.key` gives the position of a chunk in the body, not its bytes, so a buffer keeps chunks in the order they came. `read()` still gives bytes. Only what `read()` returned has a key: anything else, such as a slice of it, raises `TypeError`.
- `open()` outside a request handler raises Flask's own error, not `ModuleNotFoundError`.
