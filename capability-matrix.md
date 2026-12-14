# Capability matrix

Verdicts: **SUPPORTED** = declared in pinned source and exercised by the deterministic harness (inventory assertion, gate-model simulation, or reference-client test). **UNSUPPORTED** = the pinned source rejects it; the exact error token/limit is stated and the rejection is exercised in the gate model. **UNTESTED** = not executed; no node binary was run, so live server behaviour is never claimed as PASS. The gate model (`scripts/gate.py`) is a transcription of the source gates, not a live node.

| Capability | Verdict | Evidence |
|---|---|---|
| 74 RPC/WS commands discoverable with handler, role, condition | SUPPORTED | interface-inventory.md; checks `rpc.*` |
| 51 USER commands callable by an agent role (gate model) | SUPPORTED | check `gate.user-public-command-passes` |
| 23 ADMIN commands callable only with ADMIN role | SUPPORTED (ADMIN) / UNSUPPORTED (USER, GUEST → `noPermission` 6/401) | checks `gate.all-admin-denied-to-user`, `gate.reject-admin-as-*` |
| 11 condition-gated commands when node synced | SUPPORTED | check `rpc.conditioned-commands-present` |
| Condition-gated commands when amendment/UNL blocked or unsynced | UNSUPPORTED → `amendmentBlocked`/`unlBlocked`/`notSynced` (api v1: `noNetwork`/`noCurrent`/`noClosed`) | checks `gate.reject-*blocked`, `gate.all-conditioned-state-gated` |
| Unknown command, command≠method | UNSUPPORTED → `unknownCmd` 32/405 | checks `gate.reject-unknown-command`, `gate.reject-command-method-mismatch` |
| Missing command/method | UNSUPPORTED → `commandMissing` 47/400 | check `gate.reject-command-missing` |
| Load shedding for non-unlimited roles (job queue > 500) | UNSUPPORTED → `tooBusy` 9/503 (ADMIN/IDENTIFIED exempt) | checks `gate.reject-too-busy`, `gate.unlimited-role-bypasses-too-busy` |
| RPC request ≤ 1,000,000 bytes | SUPPORTED | check `limits.request-at-ceiling-passes` |
| RPC request > 1,000,000 bytes | UNSUPPORTED (WS: `jsonInvalid`; HTTP: 400 parse reply) | check `limits.reject-oversized-request`; findings F-03 |
| Peer message < 64 MiB | SUPPORTED | check `limits.peer-message-under-limit-passes` |
| Peer message ≥ 64 MiB (wire or uncompressed), ping > 1 KiB, unnegotiated compression | UNSUPPORTED → connection-level `message_size`/`protocol_error`, no RPC envelope | checks `limits.reject-peer-*`, `limits.reject-oversized-ping`, `limits.reject-unnegotiated-compression` |
| Peer-count config in ≤1000, out ∈ [10,1000], both-or-neither | SUPPORTED in range / UNSUPPORTED outside (config rejected at startup) | checks `limits.peer-config-valid-passes`, `limits.reject-peers-*` |
| 71 RPC error tokens with code + HTTP mapping for agent classification | SUPPORTED | checks `errors.*`; interface-inventory.md |
| 21 peer MessageTypes, 28 TM* messages, 4 gRPC methods declared | SUPPORTED (declared) | checks `peer.*`, `grpc.methods-present` |
| Live RPC responses from a running node | UNTESTED | check `live-node.rpc-responses` |
| Live peer handshake / overlay exchange | UNTESTED | check `live-node.peer-handshake` |
| Live WebSocket subscription event stream | UNTESTED | check `live-node.websocket-subscribe` |
| Actual tooBusy/slowDown timing under real load | UNTESTED | check `live-node.load-shedding` |

## Full harness verdicts (79 PASS, 0 FAIL, 4 UNTESTABLE)

Unedited output: `outputs/checks.log`.

| Verdict | Check | Detail |
|---|---|---|
| PASS | `rpc.command-names-unique` | n=74 |
| PASS | `rpc.every-command-has-handler-and-source` | - |
| PASS | `rpc.admin-role-present` | admin=23 |
| PASS | `rpc.conditioned-commands-present` | conditioned=11 |
| PASS | `rpc.subscribe-unsubscribe-present` | - |
| PASS | `peer.message-type-values-unique` | n=21 |
| PASS | `peer.tm-messages-present` | n=28 |
| PASS | `grpc.methods-present` | n=4 |
| PASS | `ports.rpc-peer-ws-grpc-present` | port_grpc=50051,port_peer=2559,port_rpc_admin_local=5005,port_ws_admin_local=6006,port_ws_public=6005 |
| PASS | `api.version-range-ordered` | min=1 max=2 beta=3 |
| PASS | `roles.enum-extracted` | GUEST,USER,IDENTIFIED,ADMIN,PROXY,FORBID |
| PASS | `gating-sites-all-matched` | 15/15 |
| PASS | `limits-all-matched` | 11/11 |
| PASS | `errors.tokens-unique` | n=71 |
| PASS | `errors.codes-unique` | - |
| PASS | `errors.every-row-has-enum-value-and-source` | - |
| PASS | `errors.unknownCmd` | code=32 http=405 |
| PASS | `errors.noPermission` | code=6 http=401 |
| PASS | `errors.forbidden` | code=3 http=403 |
| PASS | `errors.slowDown` | code=10 http=429 |
| PASS | `errors.tooBusy` | code=9 http=503 |
| PASS | `errors.commandMissing` | code=47 http=400 |
| PASS | `errors.amendmentBlocked` | code=14 http=503 |
| PASS | `errors.unlBlocked` | code=80 http=503 |
| PASS | `errors.notSynced` | code=18 http=503 |
| PASS | `errors.http-explicit-subset` | explicit=67/71 (rest default http=200) |
| PASS | `limits.peer-message-64mib` | bytes=67108864 |
| PASS | `limits.peer-ping-1kib` | - |
| PASS | `limits.rpc-request-1mb` | - |
| PASS | `limits.job-queue-500` | - |
| PASS | `charges.malformed-costs-more-than-reference` | malformed=100 reference=20 |
| PASS | `charges.heavy-peer-and-drop-present` | heavy_peer=2000 drop=6000 |
| PASS | `gate.user-public-command-passes` | - |
| PASS | `gate.admin-command-passes-for-admin` | - |
| PASS | `gate.unlimited-role-bypasses-too-busy` | - |
| PASS | `gate.unconditioned-command-ignores-node-state` | - |
| PASS | `gate.method-alias-passes` | - |
| PASS | `gate.reject-too-busy` | rejected: tooBusy (code=9, http=503) |
| PASS | `gate.reject-command-missing` | rejected: commandMissing (code=47, http=400) |
| PASS | `gate.reject-command-method-mismatch` | rejected: unknownCmd (code=32, http=405) |
| PASS | `gate.reject-unknown-command` | rejected: unknownCmd (code=32, http=405) |
| PASS | `gate.reject-admin-as-user` | rejected: noPermission (code=6, http=401) |
| PASS | `gate.reject-admin-as-guest` | rejected: noPermission (code=6, http=401) |
| PASS | `gate.reject-amendment-blocked` | rejected: amendmentBlocked (code=14, http=503) |
| PASS | `gate.reject-unl-blocked` | rejected: unlBlocked (code=80, http=503) |
| PASS | `gate.reject-not-synced-v2` | rejected: notSynced (code=18, http=503) |
| PASS | `gate.reject-no-network-v1-legacy` | rejected: noNetwork (code=17, http=503) |
| PASS | `gate.reject-stale-validated-ledger` | rejected: notSynced (code=18, http=503) |
| PASS | `gate.reject-no-closed-ledger-v1` | rejected: noClosed (code=15, http=503) |
| PASS | `gate.all-admin-denied-to-user` | denied=23/23 |
| PASS | `gate.all-conditioned-state-gated` | gated=11/11 |
| PASS | `limits.request-at-ceiling-passes` | - |
| PASS | `limits.reject-oversized-request` | rejected: request size 1000001 exceeds maxRequestSize 1000000 |
| PASS | `limits.peer-message-under-limit-passes` | - |
| PASS | `limits.reject-peer-message-at-64mib` | rejected: message_size: peer message at/over 64MiB limit |
| PASS | `limits.reject-peer-uncompressed-at-64mib` | rejected: message_size: peer message at/over 64MiB limit |
| PASS | `limits.reject-oversized-ping` | rejected: message_size: ping over 1KiB limit |
| PASS | `limits.ping-at-1kib-passes` | - |
| PASS | `limits.reject-unnegotiated-compression` | rejected: protocol_error: compressed message not negotiated |
| PASS | `limits.peer-config-valid-passes` | - |
| PASS | `limits.reject-peers-in-over-1000` | rejected: peers_in_max must be <= 1000 |
| PASS | `limits.reject-peers-out-under-10` | rejected: peers_out_max must be in range 10-1000 |
| PASS | `limits.reject-peers-out-over-1000` | rejected: peers_out_max must be in range 10-1000 |
| PASS | `limits.reject-peers-one-sided-config` | rejected: both peers_in_max and peers_out_max must be configured |
| PASS | `client.build-known-command` | - |
| PASS | `client.serialize-deterministic` | - |
| PASS | `client.call-roundtrip-stub-transport` | - |
| PASS | `client.reject-unknown-command` | rejected: unknown command: no_such_command_xyz |
| PASS | `client.reject-empty-command` | rejected: command must be a non-empty string |
| PASS | `client.reject-whitespace-command` | rejected: command must not contain whitespace |
| PASS | `client.reject-nonobject-params` | rejected: params must be an object |
| PASS | `client.reject-unsupported-api-version` | rejected: unsupported api_version: 99 |
| PASS | `client.reject-oversized-request` | rejected: request exceeds maxRequestSize guard |
| PASS | `client.reject-too-many-params` | rejected: too many params keys |
| PASS | `client.reject-malformed-json-response` | rejected: malformed JSON response: Expecting property name enclosed in double quotes |
| PASS | `client.reject-nonobject-response` | rejected: response must be a JSON object |
| PASS | `client.reject-error-envelope` | rejected: server error: unknownCmd |
| PASS | `client.reject-id-mismatch` | rejected: response id mismatch |
| PASS | `client.reject-empty-response` | rejected: empty response |
| UNTESTABLE | `live-node.rpc-responses` | no node binary was run; server-side behaviour unverified |
| UNTESTABLE | `live-node.peer-handshake` | no node binary was run; overlay protocol unverified |
| UNTESTABLE | `live-node.websocket-subscribe` | no node binary was run; event stream unverified |
| UNTESTABLE | `live-node.load-shedding` | gate model is a source transcription; actual tooBusy/slowDown timing unverified |

Summary line: `SUMMARY pass=79 fail=0 untestable=4`.

## Topology model verdicts (`outputs/topology.log`)

| Verdict | Check | Detail |
|---|---|---|
| PASS | `topology.flood.deg10/20/50.full_reach` | reached=100/100, duplicate_ratio 0.918/0.959/0.983 |
| PASS | `partition.k67.quorum_verdict` | side 67 reaches quorum67=67 |
| PASS | `partition.k50/k33.quorum_verdict` | sides below quorum, correctly unreachable |
| PASS | `churn.p10/p30/p50.reach_reported` | reach_ratio 1.000 in-model |
| UNTESTABLE | `live-overlay.gossip` | no node binary was run |
