#!/usr/bin/env python3
"""Extract interface + failure/limit inventory from a pinned postfiatd
checkout (stdlib only).

Usage: inventory.py <postfiatd_checkout> [out.json]
Deterministic: sorted keys, no timestamps, no absolute paths, no
host-dependent counts in output. Every entry carries a file:line source
in the pinned tree.
"""
import json, re, sys
from pathlib import Path

PIN = "0085a1ff885d6a446369cf73a4430f75af22be55"

def lines(root, rel):
    return (root / rel).read_text(errors="replace").splitlines()

def find(root, rel, pattern):
    """First (lineno, match) for regex pattern in rel, else (None, None)."""
    for i, ln in enumerate(lines(root, rel), 1):
        m = re.search(pattern, ln)
        if m:
            return i, m
    return None, None

def main():
    root = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else None

    # --- RPC handler table (static array + new-style addHandler) ---
    rel = "src/xrpld/rpc/detail/Handler.cpp"
    src = lines(root, rel)
    rpc, in_array = [], False
    for i, ln in enumerate(src, 1):
        if "handlerArray[]" in ln:
            in_array = True
            continue
        if in_array and ln.strip() == "};":
            break
        if not in_array:
            continue
        if ln.strip().startswith("//"):
            continue
        m = re.search(r'\{"([a-z_]+)",\s*(?:byRef\(&)?(do\w+)?', ln)
        if m:
            handler = m.group(2)
            role = re.search(r"Role::(\w+)", ln)
            cond = re.search(r"(NO_CONDITION|NEEDS_\w+)", ln)
            j = i
            while (not handler or not role or not cond) and j < len(src) \
                    and "}," not in src[j - 1]:
                j += 1
                hm = re.search(r"byRef\(&(do\w+)\)", src[j - 1])
                handler = handler or (hm.group(1) if hm else None)
                role = role or re.search(r"Role::(\w+)", src[j - 1])
                cond = cond or re.search(r"(NO_CONDITION|NEEDS_\w+)", src[j - 1])
            rpc.append({"command": m.group(1), "handler": handler,
                        "role": role.group(1) if role else None,
                        "condition": cond.group(1) if cond else None,
                        "source": f"{rel}:{i}"})
    added = []
    for i, ln in enumerate(src, 1):
        m = re.search(r"addHandler<(\w+)>\(\)", ln)
        if m:
            added.append((m.group(1), i))
    for cls, ln_no in added:
        for hdr in sorted((root / "src/xrpld/rpc/handlers").glob("*.h")):
            txt = hdr.read_text(errors="replace").splitlines()
            if any(f"class {cls}" in t for t in txt):
                for k, t in enumerate(txt, 1):
                    m = re.search(r'name\s*(?:\[\])?\s*=\s*"([a-z_]+)"', t)
                    if m:
                        role = next((re.search(r"Role role = Role::(\w+)", x)
                                     for x in txt
                                     if "Role role = Role::" in x), None)
                        cond = next((re.search(r"Condition condition = (\w+)", x)
                                     for x in txt
                                     if "Condition condition = " in x), None)
                        rpc.append({"command": m.group(1), "handler": cls,
                                    "role": role.group(1) if role else None,
                                    "condition": cond.group(1) if cond else None,
                                    "source": f"src/xrpld/rpc/handlers/{hdr.name}:{k}",
                                    "registered_at": f"{rel}:{ln_no}"})
                        break
    rpc.sort(key=lambda r: r["command"])

    # --- Peer protocol ---
    prel = "include/xrpl/proto/ripple.proto"
    psrc = lines(root, prel)
    mtypes, in_enum = [], False
    for i, ln in enumerate(psrc, 1):
        if ln.startswith("enum MessageType"):
            in_enum = True
            continue
        if in_enum and ln.strip() == "}":
            break
        if in_enum:
            m = re.match(r"\s*(mt\w+)\s*=\s*(\d+);", ln)
            if m:
                mtypes.append({"name": m.group(1), "value": int(m.group(2)),
                               "source": f"{prel}:{i}"})
    tm = [{"message": m.group(1), "source": f"{prel}:{i}"}
          for i, ln in enumerate(psrc, 1)
          for m in [re.match(r"message (TM\w+) \{", ln)] if m]

    # --- gRPC service ---
    grel = "include/xrpl/proto/org/xrpl/rpc/v1/xrp_ledger.proto"
    grpc = [{"method": m.group(1), "source": f"{grel}:{i}"}
            for i, ln in enumerate(lines(root, grel), 1)
            for m in [re.search(r"rpc (\w+)\(", ln)] if m]

    # --- Ports from example config ---
    crel = "cfg/postfiatd-example.cfg"
    ports, section = [], None
    for i, ln in enumerate(lines(root, crel), 1):
        m = re.match(r"\[(port_\w+)\]", ln.strip())
        if m:
            section = {"section": m.group(1), "source": f"{crel}:{i}"}
            ports.append(section)
            continue
        if section is not None:
            m = re.match(r"(port|protocol)\s*=\s*(\S+)", ln.strip())
            if m:
                section[m.group(1)] = int(m.group(2)) if m.group(1) == "port" else m.group(2)
            elif ln.strip().startswith("["):
                section = None
    ports = [p for p in ports if "port" in p]

    # --- API versions ---
    arel = "include/xrpl/protocol/ApiVersion.h"
    api = {}
    for i, ln in enumerate(lines(root, arel), 1):
        m = re.search(r"(api\w+Version)\s*=\s*apiVersion<(\d+)>", ln)
        if m:
            api[m.group(1)] = {"value": int(m.group(2)), "source": f"{arel}:{i}"}

    # --- RPC error codes: enum values + token/message/HTTP table ---
    erel = "include/xrpl/protocol/ErrorCodes.h"
    enum_vals = {}
    for i, ln in enumerate(lines(root, erel), 1):
        m = re.match(r"\s*(rpc[A-Z_]+)\s*=\s*(-?\d+)\s*[,/]", ln)
        if m and m.group(1) != "rpcLAST":
            enum_vals[m.group(1)] = {"value": int(m.group(2)),
                                     "source": f"{erel}:{i}"}
    trel = "src/libxrpl/protocol/ErrorCodes.cpp"
    errors = []
    for i, ln in enumerate(lines(root, trel), 1):
        m = re.match(r'\s*\{(rpc[A-Z_]+),\s*"([^"]+)",\s*"([^"]*)"(?:,\s*(\d+))?\}',
                     ln)
        if m:
            errors.append({
                "code_name": m.group(1),
                "code": enum_vals.get(m.group(1), {}).get("value"),
                "token": m.group(2),
                "message": m.group(3),
                # ErrorInfo default ctor / 3-arg ctor: http_status 200
                "http_status": int(m.group(4)) if m.group(4) else 200,
                "http_explicit": bool(m.group(4)),
                "source": f"{trel}:{i}",
                "enum_source": enum_vals.get(m.group(1), {}).get("source"),
            })
    errors.sort(key=lambda e: (e["code"] is None, e["code"], e["code_name"]))

    # --- Roles and conditions ---
    rrel = "src/xrpld/rpc/Role.h"
    ln_no, m = find(root, rrel, r"enum class Role \{ ([^}]+) \}")
    roles = {"values": [v.strip() for v in m.group(1).split(",")],
             "source": f"{rrel}:{ln_no}"}
    hrel = "src/xrpld/rpc/detail/Handler.h"
    conds = []
    for i, ln in enumerate(lines(root, hrel), 1):
        m = re.match(r"\s*(NO_CONDITION|NEEDS_\w+)\s*=\s*([^,]+),", ln)
        if m:
            conds.append({"name": m.group(1), "expr": m.group(2).strip(),
                          "source": f"{hrel}:{i}"})

    # --- Limits and charges (named constants, extracted verbatim) ---
    limits = []
    def limit(name, relpath, pattern, value, unit, note):
        ln_no, m = find(root, relpath, pattern)
        limits.append({"name": name, "value": value, "unit": unit,
                       "note": note,
                       "source": f"{relpath}:{ln_no}" if ln_no else None,
                       "matched": bool(m)})

    # megabytes(64): kilobytes(kilobytes(64)) = 64*1024*1024 (ByteUtilities.h)
    limit("peer_max_message_size", "src/xrpld/overlay/Message.h",
          r"maximiumMessageSize = megabytes\((\d+)\)", 64 * 1024 * 1024,
          "bytes", "megabytes(64); reject at >= limit (ProtocolMessage.h)")
    limit("peer_max_ping_size", "src/xrpld/overlay/Message.h",
          r"maximumPingMessageSize = kilobytes\((\d+)\)", 1024,
          "bytes", "kilobytes(1); reject ping above limit incl. header")
    limit("rpc_max_request_size", "src/xrpld/rpc/detail/Tuning.h",
          r"maxRequestSize = (\d+)", 1000000, "bytes",
          "HTTP/WS request size ceiling in ServerHandler")
    limit("rpc_max_job_queue_clients", "src/xrpld/rpc/detail/Tuning.h",
          r"maxJobQueueClients = (\d+)", 500, "jobs",
          "non-unlimited roles get rpcTOO_BUSY above this queue depth")
    limit("rpc_max_pathfinds_in_progress", "src/xrpld/rpc/detail/Tuning.h",
          r"maxPathfindsInProgress = (\d+)", 2, "pathfinds", "")
    limit("rpc_max_pathfind_job_count", "src/xrpld/rpc/detail/Tuning.h",
          r"maxPathfindJobCount = (\d+)", 50, "jobs", "")
    limit("ledger_data_binary_page_length", "src/xrpld/rpc/detail/Tuning.h",
          r"binaryPageLength = (\d+)", 2048, "pages", "")
    limit("ledger_data_json_page_length", "src/xrpld/rpc/detail/Tuning.h",
          r"jsonPageLength = (\d+)", 256, "pages", "")
    limit("overlay_max_tx_queue_size", "src/xrpld/overlay/ReduceRelayCommon.h",
          r"MAX_TX_QUEUE_SIZE = (\d+)", 10000, "transactions", "")
    # Peer-count config validation bounds (Config.cpp): in <= 1000,
    # out in [10, 1000], both-or-neither.
    ln_no, m = find(root, "src/xrpld/core/detail/Config.cpp",
                    r"\*peers_in_max > 1000")
    limits.append({"name": "peers_in_max_ceiling", "value": 1000,
                   "unit": "peers", "note": "config rejected above this",
                   "source": f"src/xrpld/core/detail/Config.cpp:{ln_no}",
                   "matched": bool(m)})
    ln_no, m = find(root, "src/xrpld/core/detail/Config.cpp",
                    r"\*peers_out_max < 10 \|\| \*peers_out_max > 1000")
    limits.append({"name": "peers_out_max_range", "value": [10, 1000],
                   "unit": "peers", "note": "config rejected outside range",
                   "source": f"src/xrpld/core/detail/Config.cpp:{ln_no}",
                   "matched": bool(m)})

    frel = "src/libxrpl/resource/Fees.cpp"
    charges = []
    for i, ln in enumerate(lines(root, frel), 1):
        m = re.match(r'Charge const (fee\w+)\((\d+),\s*"([^"]+)"\)', ln)
        if m:
            charges.append({"name": m.group(1), "charge": int(m.group(2)),
                            "label": m.group(3), "source": f"{frel}:{i}"})
    charges.sort(key=lambda c: c["name"])

    # --- Gating / failure sites (where each failure is produced) ---
    sites = []
    for name, relpath, pattern in [
        ("too_busy_gate", "src/xrpld/rpc/detail/RPCHandler.cpp",
         r"return rpcTOO_BUSY;"),
        ("command_missing_gate", "src/xrpld/rpc/detail/RPCHandler.cpp",
         r"return rpcCOMMAND_MISSING;"),
        ("admin_gate", "src/xrpld/rpc/detail/RPCHandler.cpp",
         r"handler->role_ == Role::ADMIN"),
        ("no_permission_gate", "src/xrpld/rpc/detail/RPCHandler.cpp",
         r"return rpcNO_PERMISSION;"),
        ("condition_gate_call", "src/xrpld/rpc/detail/RPCHandler.cpp",
         r"conditionMet\(handler->condition_"),
        ("amendment_blocked_gate", hrel, r"return rpcAMENDMENT_BLOCKED;"),
        ("expired_validator_list_gate", hrel,
         r"return rpcEXPIRED_VALIDATOR_LIST;"),
        ("not_synced_gate", hrel, r"return rpcNOT_SYNCED;"),
        ("ws_slow_down_gate", "src/xrpld/rpc/detail/ServerHandler.cpp",
         r"rpcError\(rpcSLOW_DOWN\)"),
        ("ws_forbidden_gate", "src/xrpld/rpc/detail/ServerHandler.cpp",
         r"rpcError\(rpcFORBIDDEN\)"),
        ("ws_malformed_charge", "src/xrpld/rpc/detail/ServerHandler.cpp",
         r"charge\(Resource::feeMalformedRPC\)"),
        ("request_size_gate", "src/xrpld/rpc/detail/ServerHandler.cpp",
         r"size > RPC::Tuning::maxRequestSize"),
        ("peer_message_size_gate",
         "src/xrpld/overlay/detail/ProtocolMessage.h",
         r"payload_wire_size >= maximiumMessageSize"),
        ("peer_ping_size_gate", "src/xrpld/overlay/detail/ProtocolMessage.h",
         r"maximumPingMessageSize\)"),
        ("unlimited_roles", "src/xrpld/rpc/detail/Role.cpp",
         r"role == Role::ADMIN \|\| role == Role::IDENTIFIED"),
    ]:
        ln_no, m = find(root, relpath, pattern)
        sites.append({"name": name,
                      "source": f"{relpath}:{ln_no}" if ln_no else None,
                      "matched": bool(m)})

    inv = {"pinned_commit": PIN, "rpc_commands": rpc,
           "peer_message_types": mtypes, "peer_messages": tm,
           "grpc_methods": grpc, "config_ports": ports,
           "api_versions": api, "error_codes": errors,
           "roles": roles, "conditions": conds, "limits": limits,
           "resource_charges": charges, "gating_sites": sites,
           "counts": {"rpc_commands": len(rpc),
                      "rpc_admin": sum(r["role"] == "ADMIN" for r in rpc),
                      "peer_message_types": len(mtypes),
                      "peer_messages": len(tm),
                      "grpc_methods": len(grpc),
                      "config_ports": len(ports),
                      "error_codes": len(errors),
                      "error_codes_http_explicit":
                          sum(e["http_explicit"] for e in errors),
                      "limits": len(limits),
                      "resource_charges": len(charges),
                      "gating_sites": len(sites),
                      "gating_sites_matched": sum(s["matched"] for s in sites)}}
    text = json.dumps(inv, indent=2, sort_keys=True) + "\n"
    if out:
        out.write_text(text)
    c = inv["counts"]
    print(f"rpc_commands={c['rpc_commands']} rpc_admin={c['rpc_admin']} "
          f"peer_message_types={c['peer_message_types']} "
          f"peer_messages={c['peer_messages']} grpc_methods={c['grpc_methods']} "
          f"config_ports={c['config_ports']} error_codes={c['error_codes']} "
          f"limits={c['limits']} resource_charges={c['resource_charges']} "
          f"gating_sites={c['gating_sites_matched']}/{c['gating_sites']}")
    for r in rpc:
        print(f"RPC {r['command']} role={r['role']} cond={r['condition']} {r['source']}")
    for e in errors:
        print(f"ERR {e['code']} {e['token']} http={e['http_status']} {e['source']}")
    for lim in limits:
        print(f"LIMIT {lim['name']}={lim['value']} {lim['source']}")
    print("INVENTORY OK")

if __name__ == "__main__":
    main()
