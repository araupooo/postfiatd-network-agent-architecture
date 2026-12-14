#!/usr/bin/env python3
"""Deterministic conformance + negative tests. No live node.

Layers: (1) source-derived inventory assertions over
outputs/inventory.json, (2) gate-model tests (scripts/gate.py, a
transcription of the pinned source gates — simulation, not live
behaviour), (3) reference-client positive/negative tests.
Prints one verdict line per check; exit 1 if any FAIL.
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import client, gate

ROOT = Path(__file__).resolve().parent.parent
inv = json.loads((ROOT / "outputs/inventory.json").read_text())
results = []
def check(name, ok, detail=""):
    results.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())

rpc = inv["rpc_commands"]; names = [r["command"] for r in rpc]
admin = [r for r in rpc if r["role"] == "ADMIN"]
conditioned = [r for r in rpc if r["condition"] not in (None, "NO_CONDITION")]

# --- inventory conformance ---
check("rpc.command-names-unique", len(names) == len(set(names)), f"n={len(names)}")
check("rpc.every-command-has-handler-and-source",
      all(r["handler"] and ":" in r["source"]
          and r["source"].rsplit(":", 1)[1].isdigit() for r in rpc))
check("rpc.admin-role-present", len(admin) > 0, f"admin={len(admin)}")
check("rpc.conditioned-commands-present", len(conditioned) > 0,
      f"conditioned={len(conditioned)}")
check("rpc.subscribe-unsubscribe-present",
      {"subscribe", "unsubscribe"} <= set(names))
mt = inv["peer_message_types"]
check("peer.message-type-values-unique",
      len({t["value"] for t in mt}) == len(mt), f"n={len(mt)}")
check("peer.tm-messages-present", len(inv["peer_messages"]) > 0,
      f"n={len(inv['peer_messages'])}")
check("grpc.methods-present", len(inv["grpc_methods"]) > 0,
      f"n={len(inv['grpc_methods'])}")
ports = {p["section"]: p for p in inv["config_ports"]}
check("ports.rpc-peer-ws-grpc-present",
      {"port_rpc_admin_local", "port_peer", "port_ws_admin_local",
       "port_ws_public", "port_grpc"} <= set(ports),
      ",".join(f"{k}={ports[k]['port']}" for k in sorted(ports)))
api = inv["api_versions"]
check("api.version-range-ordered",
      api["apiMinimumSupportedVersion"]["value"]
      <= api["apiMaximumSupportedVersion"]["value"]
      <= api["apiBetaVersion"]["value"],
      f"min={api['apiMinimumSupportedVersion']['value']} "
      f"max={api['apiMaximumSupportedVersion']['value']} "
      f"beta={api['apiBetaVersion']['value']}")
check("roles.enum-extracted",
      inv["roles"]["values"] == ["GUEST", "USER", "IDENTIFIED", "ADMIN",
                                 "PROXY", "FORBID"],
      ",".join(inv["roles"]["values"]))
check("gating-sites-all-matched",
      all(s["matched"] for s in inv["gating_sites"]),
      f"{sum(s['matched'] for s in inv['gating_sites'])}/{len(inv['gating_sites'])}")
check("limits-all-matched", all(l["matched"] for l in inv["limits"]),
      f"{sum(l['matched'] for l in inv['limits'])}/{len(inv['limits'])}")

# --- error-code table ---
errs = inv["error_codes"]
by_token = {e["token"]: e for e in errs}
check("errors.tokens-unique", len(by_token) == len(errs), f"n={len(errs)}")
check("errors.codes-unique",
      len({e["code"] for e in errs}) == len(errs))
check("errors.every-row-has-enum-value-and-source",
      all(e["code"] is not None and e["enum_source"] for e in errs))
for token, code, http in [("unknownCmd", 32, 405), ("noPermission", 6, 401),
                          ("forbidden", 3, 403), ("slowDown", 10, 429),
                          ("tooBusy", 9, 503), ("commandMissing", 47, 400),
                          ("amendmentBlocked", 14, 503),
                          ("unlBlocked", 80, 503), ("notSynced", 18, 503)]:
    e = by_token.get(token, {})
    check(f"errors.{token}", e.get("code") == code
          and e.get("http_status") == http,
          f"code={e.get('code')} http={e.get('http_status')}")
check("errors.http-explicit-subset",
      0 < inv["counts"]["error_codes_http_explicit"] < len(errs),
      f"explicit={inv['counts']['error_codes_http_explicit']}/{len(errs)} "
      f"(rest default http=200)")

# --- limits / charges ---
lim = {l["name"]: l["value"] for l in inv["limits"]}
check("limits.peer-message-64mib", lim["peer_max_message_size"] == 64 * 1024 * 1024,
      f"bytes={lim['peer_max_message_size']}")
check("limits.peer-ping-1kib", lim["peer_max_ping_size"] == 1024)
check("limits.rpc-request-1mb", lim["rpc_max_request_size"] == 1000000)
check("limits.job-queue-500", lim["rpc_max_job_queue_clients"] == 500)
chg = {c["name"]: c["charge"] for c in inv["resource_charges"]}
check("charges.malformed-costs-more-than-reference",
      chg["feeMalformedRPC"] > chg["feeReferenceRPC"],
      f"malformed={chg['feeMalformedRPC']} reference={chg['feeReferenceRPC']}")
check("charges.heavy-peer-and-drop-present",
      chg.get("feeHeavyBurdenPeer", 0) > 0 and chg.get("feeDrop", 0) > 0,
      f"heavy_peer={chg.get('feeHeavyBurdenPeer')} drop={chg.get('feeDrop')}")

# --- gate model: positive paths ---
def gate_ok(name, fn):
    try:
        fn(); check(name, True)
    except Exception as e:  # noqa: BLE001 - verdict line carries detail
        check(name, False, f"raised: {e}")

def gate_rejects(name, token, fn):
    try:
        fn(); check(name, False, "no error raised")
    except gate.GateError as e:
        check(name, e.token == token, f"rejected: {e}")
    except ValueError as e:
        check(name, token in str(e), f"rejected: {e}")

gate_ok("gate.user-public-command-passes",
        lambda: gate.classify_rpc("server_info", role="USER"))
gate_ok("gate.admin-command-passes-for-admin",
        lambda: gate.classify_rpc(admin[0]["command"], role="ADMIN"))
gate_ok("gate.unlimited-role-bypasses-too-busy",
        lambda: gate.classify_rpc("server_info", role="IDENTIFIED",
                                  job_count=10_000))
gate_ok("gate.unconditioned-command-ignores-node-state",
        lambda: gate.classify_rpc("server_info", role="USER",
                                  amendment_blocked=True,
                                  operating_mode="DISCONNECTED"))
gate_ok("gate.method-alias-passes",
        lambda: gate.classify_rpc(method="server_info", role="USER"))

# --- gate model: negative tests (failure behaviour) ---
gate_rejects("gate.reject-too-busy", "tooBusy",
             lambda: gate.classify_rpc("server_info", role="USER",
                                       job_count=501))
gate_rejects("gate.reject-command-missing", "commandMissing",
             lambda: gate.classify_rpc(role="USER"))
gate_rejects("gate.reject-command-method-mismatch", "unknownCmd",
             lambda: gate.classify_rpc("server_info", "ping", role="USER"))
gate_rejects("gate.reject-unknown-command", "unknownCmd",
             lambda: gate.classify_rpc("no_such_command_xyz", role="USER"))
gate_rejects("gate.reject-admin-as-user", "noPermission",
             lambda: gate.classify_rpc(admin[0]["command"], role="USER"))
gate_rejects("gate.reject-admin-as-guest", "noPermission",
             lambda: gate.classify_rpc(admin[-1]["command"], role="GUEST"))
cond_cmd = conditioned[0]["command"]
gate_rejects("gate.reject-amendment-blocked", "amendmentBlocked",
             lambda: gate.classify_rpc(cond_cmd, role="USER",
                                       amendment_blocked=True))
gate_rejects("gate.reject-unl-blocked", "unlBlocked",
             lambda: gate.classify_rpc(cond_cmd, role="USER",
                                       unl_blocked=True))
gate_rejects("gate.reject-not-synced-v2", "notSynced",
             lambda: gate.classify_rpc(cond_cmd, role="USER", api_version=2,
                                       operating_mode="CONNECTED"))
gate_rejects("gate.reject-no-network-v1-legacy", "noNetwork",
             lambda: gate.classify_rpc(cond_cmd, role="USER", api_version=1,
                                       operating_mode="CONNECTED"))
gate_rejects("gate.reject-stale-validated-ledger", "notSynced",
             lambda: gate.classify_rpc(cond_cmd, role="USER",
                                       validated_age_ok=False))
gate_rejects("gate.reject-no-closed-ledger-v1", "noClosed",
             lambda: gate.classify_rpc(cond_cmd, role="USER", api_version=1,
                                       closed_ledger=False))
# every ADMIN command denied to USER; every conditioned command state-gated
denied = 0
for r in admin:
    try:
        gate.classify_rpc(r["command"], role="USER")
    except gate.GateError as e:
        denied += e.token == "noPermission"
check("gate.all-admin-denied-to-user", denied == len(admin),
      f"denied={denied}/{len(admin)}")
gated = 0
for r in conditioned:
    try:
        gate.classify_rpc(r["command"], role="ADMIN",
                          operating_mode="DISCONNECTED")
    except gate.GateError as e:
        gated += e.token == "notSynced"
check("gate.all-conditioned-state-gated", gated == len(conditioned),
      f"gated={gated}/{len(conditioned)}")

# --- limit enforcement model: negative tests ---
gate_ok("limits.request-at-ceiling-passes",
        lambda: gate.check_request_size(1_000_000))
gate_rejects("limits.reject-oversized-request", "maxRequestSize",
             lambda: gate.check_request_size(1_000_001))
gate_ok("limits.peer-message-under-limit-passes",
        lambda: gate.check_peer_message(1024, 1024))
gate_rejects("limits.reject-peer-message-at-64mib", "message_size",
             lambda: gate.check_peer_message(64 * 1024 * 1024, 1024))
gate_rejects("limits.reject-peer-uncompressed-at-64mib", "message_size",
             lambda: gate.check_peer_message(1024, 64 * 1024 * 1024))
gate_rejects("limits.reject-oversized-ping", "message_size",
             lambda: gate.check_peer_message(2048, 2048, is_ping=True))
gate_ok("limits.ping-at-1kib-passes",
        lambda: gate.check_peer_message(1024, 1000, is_ping=True,
                                        header_size=24))
gate_rejects("limits.reject-unnegotiated-compression", "protocol_error",
             lambda: gate.check_peer_message(1024, 1024,
                                             compression_enabled=False,
                                             compressed=True))
gate_ok("limits.peer-config-valid-passes",
        lambda: gate.validate_peer_config(100, 50))
gate_rejects("limits.reject-peers-in-over-1000", "peers_in_max",
             lambda: gate.validate_peer_config(1001, 50))
gate_rejects("limits.reject-peers-out-under-10", "peers_out_max",
             lambda: gate.validate_peer_config(100, 9))
gate_rejects("limits.reject-peers-out-over-1000", "peers_out_max",
             lambda: gate.validate_peer_config(100, 1001))
gate_rejects("limits.reject-peers-one-sided-config", "both",
             lambda: gate.validate_peer_config(100, None))

# --- reference client ---
known = set(names)
req = client.build_request("server_info", {}, known_commands=known)
check("client.build-known-command", req["method"] == "server_info")
check("client.serialize-deterministic",
      client.serialize(req) == client.serialize(
          client.build_request("server_info", {}, known_commands=known)))
res = client.call("ping", {}, lambda s: '{"result":{"status":"success"},"id":1}',
                  known_commands=known)
check("client.call-roundtrip-stub-transport", res["status"] == "success")

def client_rejects(name, fn):
    try:
        fn(); check(name, False, "no error raised")
    except client.ClientError as e:
        check(name, True, f"rejected: {e}")

client_rejects("client.reject-unknown-command",
               lambda: client.build_request("no_such_command_xyz", {},
                                            known_commands=known))
client_rejects("client.reject-empty-command",
               lambda: client.build_request("", {}))
client_rejects("client.reject-whitespace-command",
               lambda: client.build_request("server info", {}))
client_rejects("client.reject-nonobject-params",
               lambda: client.build_request("ping", [1, 2]))
client_rejects("client.reject-unsupported-api-version",
               lambda: client.build_request("ping", {}, api_version=99))
client_rejects("client.reject-oversized-request",
               lambda: client.build_request("ping", {"blob": "x" * 2_000_000}))
client_rejects("client.reject-too-many-params",
               lambda: client.build_request(
                   "ping", {f"k{i}": i for i in range(100)}))
client_rejects("client.reject-malformed-json-response",
               lambda: client.parse_response("{not json"))
client_rejects("client.reject-nonobject-response",
               lambda: client.parse_response("[1,2,3]"))
client_rejects("client.reject-error-envelope",
               lambda: client.parse_response(
                   '{"result":{"status":"error","error":"unknownCmd"}}'))
client_rejects("client.reject-id-mismatch",
               lambda: client.parse_response('{"result":{},"id":7}',
                                             expect_id=1))
client_rejects("client.reject-empty-response",
               lambda: client.parse_response("  "))

untestable = [
    "live-node.rpc-responses no node binary was run; server-side behaviour unverified",
    "live-node.peer-handshake no node binary was run; overlay protocol unverified",
    "live-node.websocket-subscribe no node binary was run; event stream unverified",
    "live-node.load-shedding gate model is a source transcription; "
    "actual tooBusy/slowDown timing unverified",
]
for u in untestable:
    print(f"UNTESTABLE {u}")
fails = [r for r in results if not r[1]]
print(f"SUMMARY pass={len(results) - len(fails)} fail={len(fails)} "
      f"untestable={len(untestable)}")
sys.exit(1 if fails else 0)
