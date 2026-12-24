# Changelog

## 0.1.9

- `FlaskRequestReader.read()` returns `None` at the end of the request body. Before, it raised `StopIteration`, which made `for chunk in reader` and a `StreamBuffer` end in an error. A loop that waited for the exception must now test for `None`, or iterate over the reader.
- Iterating over the reader ends with the request body.
- `FlaskRequestReader.key` gives the position of a chunk in the body, not its bytes, so a buffer keeps chunks in the order they came. `read()` still gives bytes.
- `open()` outside a request handler raises Flask's own error, not `ModuleNotFoundError`.
