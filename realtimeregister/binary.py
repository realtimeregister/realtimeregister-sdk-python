# coding: utf-8
"""`format: byte` values: the caller deals in bytes, the wire in base64.

The api carries binary content as base64 text in the body of a certificate download,
which is not the caller's business. A download hands back the decoded bytes - the zip archive, PEM text or PKCS#7 container the
`format` asked for - so writing them to a file writes the certificate, not its base64. A
byte field of a model, should the spec declare one, is `bytes`: it is encoded when the
model is serialized and decoded when one is read from json.

Decoding is strict: standard base64 with its padding, where only whitespace (the line
breaks base64 is often wrapped at) is ignored. Anything else is an error rather than
garbage, and the decoded bytes never pass through a text decoding.
"""
import base64
import binascii
import re
from typing import Any, Union

from pydantic import BeforeValidator, PlainSerializer, Strict
from typing_extensions import Annotated

from realtimeregister.exceptions import ApiValueError

_WHITESPACE = re.compile(rb"\s+")


def encode(data: bytes) -> str:
    """The base64 text of `data`: standard alphabet, padded, on one line."""
    return base64.b64encode(data).decode("ascii")


def decode(text: Union[str, bytes]) -> bytes:
    """The bytes `text` encodes; raises ApiValueError when it is not base64."""
    try:
        raw = text.encode("ascii") if isinstance(text, str) else bytes(text)
        return base64.b64decode(_WHITESPACE.sub(b"", raw), validate=True)
    except (UnicodeEncodeError, binascii.Error) as error:
        raise ApiValueError(f"not base64: {error}") from error


def _read(value: Any) -> Any:
    # json -> model: the wire's base64 text becomes the bytes it encodes; bytes-like
    # values are taken as they are
    if isinstance(value, str):
        return decode(value)
    if isinstance(value, (bytearray, memoryview)):
        return bytes(value)
    return value


Binary = Annotated[
    bytes,
    Strict(),
    BeforeValidator(_read),
    PlainSerializer(encode, return_type=str),
]
"""The type of a `format: byte` model field: `bytes` in python, base64 text in json."""
