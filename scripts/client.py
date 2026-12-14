#!/usr/bin/env python3
"""Reference agent client for the postfiatd RPC surface (stdlib only).

Builds/validates requests and parses responses. No sockets: transport is
injected, so behaviour is testable without a live node. The request-size
guard mirrors the server ceiling Tuning::maxRequestSize = 1000000 bytes
(src/xrpld/rpc/detail/Tuning.h, extracted in outputs/inventory.json);
the params-key cap is a client-side guard only, not a server claim.
"""
import json

MAX_REQUEST_BYTES = 1_000_000      # mirrors server maxRequestSize
MAX_PARAMS_KEYS = 64               # client-side guard only
SUPPORTED_API_VERSIONS = (1, 2)    # apiMinimumSupported..apiMaximumSupported

class ClientError(ValueError):
    pass

def build_request(command, params=None, *, known_commands=None, api_version=2,
                  request_id=1):
    if not isinstance(command, str) or not command:
        raise ClientError("command must be a non-empty string")
    if command != command.strip() or any(c.isspace() for c in command):
        raise ClientError("command must not contain whitespace")
    if known_commands is not None and command not in known_commands:
        raise ClientError(f"unknown command: {command}")
    if api_version not in SUPPORTED_API_VERSIONS:
        raise ClientError(f"unsupported api_version: {api_version!r}")
    if params is None:
        params = {}
    if not isinstance(params, dict):
        raise ClientError("params must be an object")
    if len(params) > MAX_PARAMS_KEYS:
        raise ClientError("too many params keys")
    for k in params:
        if not isinstance(k, str) or not k:
            raise ClientError("params keys must be non-empty strings")
    req = {"method": command, "params": [dict(params, api_version=api_version)],
           "id": request_id}
    blob = json.dumps(req, sort_keys=True, separators=(",", ":")).encode()
    if len(blob) > MAX_REQUEST_BYTES:
        raise ClientError("request exceeds maxRequestSize guard")
    return req

def serialize(request):
    return json.dumps(request, sort_keys=True, separators=(",", ":"))

def parse_response(text, *, expect_id=None):
    """Returns result dict; raises ClientError on malformed JSON,
    non-object bodies, id mismatch, or error envelopes. Error envelopes
    carry the server token (e.g. unknownCmd) for gate classification."""
    if isinstance(text, (bytes, bytearray)):
        if len(text) > MAX_REQUEST_BYTES:
            raise ClientError("response exceeds size guard")
        text = bytes(text).decode("utf-8", "strict")
    if not isinstance(text, str) or not text.strip():
        raise ClientError("empty response")
    try:
        obj = json.loads(text)
    except json.JSONDecodeError as e:
        raise ClientError(f"malformed JSON response: {e.msg}") from None
    if not isinstance(obj, dict):
        raise ClientError("response must be a JSON object")
    if expect_id is not None and "id" in obj and obj["id"] != expect_id:
        raise ClientError("response id mismatch")
    result = obj.get("result", obj)
    if not isinstance(result, dict):
        raise ClientError("result must be a JSON object")
    if result.get("status") == "error" or "error" in result:
        raise ClientError(f"server error: {result.get('error', 'unknown')}")
    return result

def call(command, params, transport, *, known_commands=None, api_version=2):
    """transport(serialized_request:str) -> response text. Injected."""
    req = build_request(command, params, known_commands=known_commands,
                        api_version=api_version)
    return parse_response(transport(serialize(req)), expect_id=req["id"])
