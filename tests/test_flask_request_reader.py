"""FlaskRequestReader inside a request made by Flask's test client: no server, no network."""

import itertools
import time

import pytest
from flask import Flask

from flaskstream2py import FlaskRequestReader

BODY = b"zz-aa-mm"
PARTS = [b"zz-", b"aa-", b"mm"]
PATIENCE_S = 10  # for a loaded machine; nothing waits this long when all is well


def wait_until(condition):
    deadline = time.monotonic() + PATIENCE_S
    while not condition():
        assert time.monotonic() < deadline, "waited too long"
        time.sleep(0.005)


@pytest.fixture
def request_context():
    with Flask(__name__).test_request_context("/", method="POST", data=BODY):
        yield


def test_iterating_ends_with_the_body(request_context):
    with FlaskRequestReader(chk_size=3) as reader:
        assert list(itertools.islice(reader, 10)) == PARTS


def test_read_gives_none_at_the_end_of_the_body(request_context):
    with FlaskRequestReader(chk_size=3) as reader:
        assert [reader.read() for _ in range(5)] == [*PARTS, None, None]


def test_keys_follow_the_order_of_arrival(request_context):
    with FlaskRequestReader(chk_size=3) as reader:
        parts = [reader.read() for _ in PARTS]
        assert [reader.key(part) for part in parts] == [0, 3, 6]
        assert all(isinstance(part, bytes) for part in parts)


def test_a_reader_opened_again_counts_from_the_start():
    reader = FlaskRequestReader(chk_size=3)
    for _ in range(2):
        with Flask(__name__).test_request_context("/", method="POST", data=BODY):
            with reader:
                assert [reader.key(part) for part in reader] == [0, 3, 6]


def test_a_buffer_gives_the_body_in_order(request_context):
    with FlaskRequestReader(chk_size=3).stream_buffer(maxlen=10) as buffer:
        wait_until(lambda: len(buffer.source_buffer) == len(PARTS))
        assert buffer.mk_reader().range(0, 100) == PARTS
        assert buffer.mk_reader().range(3, 6) == PARTS[1:]


def test_an_empty_body_has_no_parts():
    with Flask(__name__).test_request_context("/", method="POST"):
        with FlaskRequestReader() as reader:
            assert reader.read() is None
            assert list(itertools.islice(reader, 10)) == []


def test_only_what_read_returned_has_a_key(request_context):
    with FlaskRequestReader(chk_size=3) as reader:
        part = reader.read()
        for other in (part[1:], bytes(part), None):
            with pytest.raises(TypeError, match="read"):
                reader.key(other)


def test_open_outside_a_request_says_so():
    with pytest.raises(RuntimeError, match="outside of request context"):
        FlaskRequestReader().open()
