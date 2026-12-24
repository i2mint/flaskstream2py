"""
FlaskRequest Source
"""

from flask import request

from stream2py import SourceReader


class _BodyPart(bytes):
    """Some bytes of a request body that know how many bytes of it came before them."""

    offset: int


class FlaskRequestReader(SourceReader):
    """A source reader that reads from an incoming HTTP request using Flask.
    Must be instantiated from a Flask request handler function to ensure
    that the flask.request context is available.

    >>> from flask import Flask
    >>> from flaskstream2py.flask_request_reader import FlaskRequestReader
    >>> app = Flask(__name__)

    >>> def toy_callback(b: bytes, n_bytes_to_show=5):
    ...     print(f"Read {len(b)} bytes. First {n_bytes_to_show}: {b[:n_bytes_to_show]}")

    >>> @app.route('/', methods=['POST'])
    ... def handle_stream():
    ...     with FlaskRequestReader(chk_size=8) as reader:
    ...         for chk in reader:
    ...             toy_callback(chk)
    ...     return 'done'

    >>> response = app.test_client().post('/', data=b'hello world')
    Read 8 bytes. First 5: b'hello'
    Read 3 bytes. First 5: b'rld'

    """

    _request = None
    _chk_size = 2048

    def __init__(self, chk_size=2048):
        """
        :param chk_size: Specifies the chunk size to read (default 2048 bytes)
        """
        self._chk_size = chk_size
        pass

    @property
    def info(self) -> dict:
        """
        Returns the __init__ arguments for the instance.

        :return: dict
        """
        _info = {"chk_size": self._chk_size}
        return _info

    def key(self, data):
        """
        Where the data starts in the request body, so that keys follow the order of arrival.

        :param data: what `read` returned (a slice or a copy of it as plain bytes does not
            know where it came from)
        :return: number of bytes of the body that came before
        """
        if not isinstance(data, _BodyPart):
            raise TypeError(f"Only what read() returned has a key, not {type(data)}")
        return data.offset

    def open(self):
        self._request = request
        self._stream = request.stream
        self._n_bytes_read = 0

    def close(self):
        self._request = None
        self._stream = None

    def read(self):
        """Reads raw bytes if the request body is not finished yet.

        :return: bytes, or None if the request body has finished. A `StreamBuffer` takes
            None to mean "nothing yet", so it goes on until it is stopped: to read just
            the body, iterate over the reader itself.
        """
        data = _BodyPart(self._stream.read(self._chk_size))
        if not data:
            return None
        data.offset = self._n_bytes_read
        self._n_bytes_read += len(data)
        return data

    def __iter__(self):
        """Iterate over the parts of the request body, to its end."""
        while (data := self.read()) is not None:
            yield data
