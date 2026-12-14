#!/usr/bin/env python3
"""Source-derived model of postfiatd agent-facing failure behaviour.

This is a SIMULATION transcribed from the pinned source, not a live node.
Each rule cites the gating site extracted into outputs/inventory.json
(`gating_sites`). Live-node behaviour remains UNTESTED; the model exists
so an agent harness can pre-flight requests and classify failures
deterministically before transport.

Gate order follows fillHandler() in src/xrpld/rpc/detail/RPCHandler.cpp:
  1. too-busy (non-unlimited role, job queue above maxJobQueueClients)
  2. command/method missing
  3. command != method, or unknown command
  4. ADMIN handler with non-ADMIN role
  5. conditionMet() state gates (Handler.h)
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_inv = json.loads((ROOT / "outputs/inventory.json").read_text())
COMMANDS = {r["command"]: r for r in _inv["rpc_commands"]}
ERRORS = {e["token"]: e for e in _inv["error_codes"]}
LIMITS = {l["name"]: l["value"] for l in _inv["limits"]}
UNLIMITED_ROLES = {"ADMIN", "IDENTIFIED"}  # Role.cpp isUnlimited()

class GateError(ValueError):
    """Failure an agent would observe, carrying the server error token."""
    def __init__(self, token):
        self.token = token
        info = ERRORS.get(token, {})
        self.code = info.get("code")
        self.http_status = info.get("http_status")
        super().__init__(f"{token} (code={self.code}, http={self.http_status})")

def classify_rpc(command=None, method=None, *, role="USER", api_version=2,
                 job_count=0, amendment_blocked=False, unl_blocked=False,
                 operating_mode="FULL", validated_age_ok=True,
                 current_vs_validated_ok=True, closed_ledger=True):
    """Return the handler entry if the request passes every source gate,
    else raise GateError with the token the pinned source returns."""
    # 1. too-busy: only non-unlimited roles are shed
    if role not in UNLIMITED_ROLES and \
            job_count > LIMITS["rpc_max_job_queue_clients"]:
        raise GateError("tooBusy")
    # 2. missing command/method
    if command is None and method is None:
        raise GateError("commandMissing")
    # 3. mismatch / unknown
    if command is not None and method is not None and command != method:
        raise GateError("unknownCmd")
    name = command if command is not None else method
    handler = COMMANDS.get(name)
    if handler is None:
        raise GateError("unknownCmd")
    # 4. admin gate
    if handler["role"] == "ADMIN" and role != "ADMIN":
        raise GateError("noPermission")
    # 5. conditionMet(): only conditioned commands are state-gated
    cond = handler["condition"]
    if cond and cond != "NO_CONDITION":
        if amendment_blocked:
            raise GateError("amendmentBlocked")
        if unl_blocked:
            raise GateError("unlBlocked")
        if operating_mode in ("DISCONNECTED", "CONNECTED"):
            # below SYNCING; api v1 keeps legacy token
            raise GateError("noNetwork" if api_version == 1 else "notSynced")
        if not validated_age_ok or not current_vs_validated_ok:
            raise GateError("noCurrent" if api_version == 1 else "notSynced")
        if not closed_ledger:
            raise GateError("noClosed" if api_version == 1 else "notSynced")
    return handler

def check_request_size(nbytes):
    """ServerHandler request-size ceiling (Tuning::maxRequestSize)."""
    if nbytes > LIMITS["rpc_max_request_size"]:
        raise ValueError(
            f"request size {nbytes} exceeds maxRequestSize "
            f"{LIMITS['rpc_max_request_size']}")
    return True

def check_peer_message(payload_wire_size, uncompressed_size, *,
                       is_ping=False, header_size=0,
                       compression_enabled=True, compressed=False):
    """ProtocolMessage.h header checks. Returns 'ok' or raises ValueError
    naming the boost::system errc the source produces. Oversize may drop
    the connection (source comment), it is not an RPC error envelope."""
    limit = LIMITS["peer_max_message_size"]
    if payload_wire_size >= limit or uncompressed_size >= limit:
        raise ValueError("message_size: peer message at/over 64MiB limit")
    if not compression_enabled and compressed:
        raise ValueError("protocol_error: compressed message not negotiated")
    if is_ping and uncompressed_size + header_size > \
            LIMITS["peer_max_ping_size"]:
        raise ValueError("message_size: ping over 1KiB limit")
    return "ok"

def validate_peer_config(peers_in_max=None, peers_out_max=None):
    """Config.cpp peer-count validation: both-or-neither, in <= 1000,
    out in [10, 1000]. Raises ValueError with the config rejection."""
    if (peers_in_max is None) != (peers_out_max is None):
        raise ValueError("both peers_in_max and peers_out_max must be configured")
    if peers_in_max is not None and peers_in_max > LIMITS["peers_in_max_ceiling"]:
        raise ValueError("peers_in_max must be <= 1000")
    lo, hi = LIMITS["peers_out_max_range"]
    if peers_out_max is not None and not lo <= peers_out_max <= hi:
        raise ValueError("peers_out_max must be in range 10-1000")
    return True
