# Claim–evidence index

Pinned commit: `0085a1ff885d6a446369cf73a4430f75af22be55` (verified with
`git rev-parse HEAD` in the local checkout before extraction; every
`file:line` below is in that tree).

Labels: **SOURCE** = read directly from pinned source at the cited line.
**HARNESS** = executed by `scripts/run_checks.py`; unedited output in
`outputs/checks.log`. **UNSUPPORTED** = not established by this pack;
stated explicitly, never inferred. Gate-model results are HARNESS over
a source transcription (`scripts/gate.py`), not live-node observations.

| # | Claim | Label | Evidence |
|---|---|---|---|
| C-01 | 74 RPC/WS commands (72 static array + `ledger`, `version` new-style), unique names, each with handler and source line | SOURCE + HARNESS | `interface-inventory.md`; `outputs/inventory.json`; checks `rpc.command-names-unique`, `rpc.every-command-has-handler-and-source` |
| C-02 | 51 USER and 23 ADMIN commands; roles GUEST/USER/IDENTIFIED/ADMIN/PROXY/FORBID | SOURCE + HARNESS | `src/xrpld/rpc/Role.h:44`; checks `rpc.admin-role-present`, `roles.enum-extracted` |
| C-03 | 11 condition-gated commands with NEEDS_CURRENT_LEDGER / NEEDS_CLOSED_LEDGER / NEEDS_NETWORK_CONNECTION | SOURCE + HARNESS | `interface-inventory.md`; check `rpc.conditioned-commands-present` |
| C-04 | 71 error-table rows, unique tokens and codes; 67 explicit HTTP statuses, 4 defaulting to HTTP 200 | SOURCE + HARNESS | `src/libxrpl/protocol/ErrorCodes.cpp`; `include/xrpl/protocol/ErrorCodes.h:188-222`; checks `errors.*` |
| C-05 | RPC request ceiling 1,000,000 bytes; oversize/malformed WS → `jsonInvalid`, HTTP → 400 | SOURCE + HARNESS | `src/xrpld/rpc/detail/Tuning.h:66`; `src/xrpld/rpc/detail/ServerHandler.cpp:343-349,627-639`; checks `limits.rpc-request-1mb`, `limits.reject-oversized-request` |
| C-06 | Resource charges: malformed RPC 100, reference RPC 20, heavy RPC 3000, drop 6000 (16 charges total) | SOURCE + HARNESS | `src/libxrpl/resource/Fees.cpp:33-44`; checks `charges.*` |
| C-07 | Peer message limit 64 MiB (`>=` rejects), ping limit 1 KiB incl. header, unnegotiated compression rejected | SOURCE + HARNESS | `src/xrpld/overlay/Message.h:34,37`; `src/xrpld/overlay/detail/ProtocolMessage.h:368-392`; checks `limits.peer-*`, `limits.reject-oversized-ping`, `limits.reject-unnegotiated-compression` |
| C-08 | ADMIN handler + non-ADMIN role → `noPermission` (6/401); all 23 ADMIN commands denied to USER in gate model | SOURCE + HARNESS | `src/xrpld/rpc/detail/RPCHandler.cpp:166-167`; checks `gate.reject-admin-as-user`, `gate.all-admin-denied-to-user` |
| C-09 | Condition gates: amendmentBlocked / unlBlocked / notSynced, api-v1 legacy noNetwork/noCurrent/noClosed; all 11 conditioned commands state-gated in model | SOURCE + HARNESS | `src/xrpld/rpc/detail/Handler.h:80-138`; checks `gate.reject-*blocked`, `gate.reject-not-synced-v2`, `gate.reject-no-network-v1-legacy`, `gate.all-conditioned-state-gated` |
| C-10 | Load shedding: non-unlimited roles → `tooBusy` (9/503) above 500 queued client jobs; ADMIN/IDENTIFIED exempt; WS threshold breach closes session, `slowDown` undelivered | SOURCE + HARNESS | `src/xrpld/rpc/detail/Tuning.h:64`; `src/xrpld/rpc/detail/RPCHandler.cpp:132-140`; `src/xrpld/rpc/detail/Role.cpp:125-128`; `src/xrpld/rpc/detail/ServerHandler.cpp:429-436`; checks `gate.reject-too-busy`, `gate.unlimited-role-bypasses-too-busy` |
| C-11 | `unknownCmd` (32/405) for unknown command and command≠method; `commandMissing` (47/400) when both absent; `forbidden` (3/403), `slowDown` (10/429) mappings | SOURCE + HARNESS | `src/libxrpl/protocol/ErrorCodes.cpp`; checks `errors.unknownCmd`, `errors.commandMissing`, `errors.forbidden`, `errors.slowDown`, `gate.reject-*` |
| C-12 | 21 peer MessageTypes (sparse 2..64), 28 TM* messages, 4 gRPC methods, 5 example-config ports, API versions 1..2 supported / 3 beta | SOURCE + HARNESS | `interface-inventory.md`; checks `peer.*`, `grpc.methods-present`, `ports.*`, `api.version-range-ordered` |
| C-13 | Peer-count config: in ≤ 1000, out ∈ [10,1000], both-or-neither; legacy `peers_max` overrides the pair | SOURCE + HARNESS | `src/xrpld/core/detail/Config.cpp:545-577`; `src/xrpld/core/Config.h:175-179`; checks `limits.peer-config-valid-passes`, `limits.reject-peers-*` |
| C-14 | Reference client builds deterministic requests and rejects unknown/empty/whitespace commands, non-object params, unsupported api_version, oversized requests, excess params, malformed/non-object/error/id-mismatched/empty responses | HARNESS | `scripts/client.py`; checks `client.*` in `outputs/checks.log` |
| C-15 | Harness result 79 PASS / 0 FAIL / 4 UNTESTABLE; reruns byte-identical; digests verify | HARNESS | `outputs/checks.log` summary line; `fresh-clone-transcript.md`; `scripts/verify_digests.py`; `SHA256SUMS` |
| C-16 | Live RPC responses, peer handshake, WebSocket subscription stream from a running node | UNSUPPORTED | No node binary was run; checks `live-node.rpc-responses`, `live-node.peer-handshake`, `live-node.websocket-subscribe` are UNTESTABLE |
| C-17 | Actual tooBusy/slowDown timing and resource-threshold values under real load | UNSUPPORTED | Gate model transcribes source order/thresholds only; check `live-node.load-shedding` is UNTESTABLE |
| C-18 | Behaviour of any commit other than the pinned `0085a1ff…`, and of postfiatl1v2 surfaces not present in this tree | UNSUPPORTED | Inventory extractor reads only the pinned checkout; no other tree was examined |
| C-19 | Standalone-mode exception to the validated-ledger-age gate | UNSUPPORTED | Source has a `standalone()` exception in `conditionMet()`; the gate model does not parameterise standalone mode, so that path is unmodelled |
| C-20 | Topology model: flood full reach n=100 deg>=10/20/50, duplicate_ratio 0.918/0.959/0.983, mean_hops 1.949/1.717/1.343; partition 67 quorum-reachable, 50/33 not; churn 10/30/50% reach_ratio 1.000 | HARNESS | `scripts/topology.py`; `outputs/topology.log` |
| C-21 | Live overlay gossip/relay suppression behaviour | UNTESTABLE | No node binary was run; topology is a seeded model, `live-overlay.gossip` UNTESTABLE |
