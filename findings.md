# Findings (severity-ranked)

Scope: agent-facing RPC/peer interfaces of postfiatd pinned at
`0085a1ff885d6a446369cf73a4430f75af22be55`, with emphasis on limits and
failure behaviour. Severity: HIGH = agent can cause harm or silent wrong
results; MEDIUM = integration breaks or misleads; LOW = friction.
Every finding maps to claim rows in `claim-evidence-index.md`. No node
binary was run: server-side behaviour is source-cited and modelled in
`scripts/gate.py`, never claimed as live-tested.

## F-01 (MEDIUM) — 23 ADMIN commands share the agent command namespace
23 of 74 commands are `Role::ADMIN` in the same handler table as the 51
USER commands, including `stop` (`src/xrpld/rpc/detail/Handler.cpp:173`),
`connect`, `wallet_propose`, `ledger_accept`, `peers`. The gate is a
single check returning `noPermission` (code 6, HTTP 401) when the
caller's role is not ADMIN (`src/xrpld/rpc/detail/RPCHandler.cpp:166-167`).
An agent harness that exposes the raw command list as equally callable
will surface node-control operations; filter by role from
`interface-inventory.md` and pre-flight with `scripts/gate.py`.
Claims: C-02, C-08.

## F-02 (MEDIUM) — Condition-gated commands fail by node state, with api-version-dependent tokens
11 commands carry a condition (`NEEDS_CURRENT_LEDGER`,
`NEEDS_CLOSED_LEDGER`, `NEEDS_NETWORK_CONNECTION`); e.g. `submit` and
`fee` need a current ledger (`src/xrpld/rpc/detail/Handler.cpp:174`).
`conditionMet()` (`src/xrpld/rpc/detail/Handler.h:80-138`) rejects any
conditioned command when amendment-blocked (`amendmentBlocked`, 503),
UNL-blocked (`unlBlocked`, 503 — note the token differs from the enum
name `rpcEXPIRED_VALIDATOR_LIST`), below SYNCING, on stale validated
ledger, or without a closed ledger. API v1 keeps legacy tokens
(`noNetwork`/`noCurrent`/`noClosed`); v2 collapses these to `notSynced`.
Agents must classify these as retryable state errors, distinct from
malformed-request errors, and must not string-match a single token
across API versions. Claims: C-03, C-09.

## F-03 (MEDIUM) — Oversize/malformed requests leave the error-table vocabulary
The RPC request ceiling is `maxRequestSize = 1000000` bytes
(`src/xrpld/rpc/detail/Tuning.h:66`). Above it — or on unparseable /
non-object JSON — WebSocket replies use error token `jsonInvalid` with
the raw buffers echoed back (`src/xrpld/rpc/detail/ServerHandler.cpp:343-349`),
and HTTP replies 400 with a parse-error body
(`src/xrpld/rpc/detail/ServerHandler.cpp:627-639`). `jsonInvalid`,
`missingCommand`, and `invalid_API_version` (ServerHandler.cpp:454-456)
are not rows in the 71-row error table, so an agent that classifies
failures only via the table will miss the malformed-input class.
Claims: C-05, C-11.

## F-04 (MEDIUM) — WebSocket load-shedding closes the session; `slowDown` is never delivered
When a WS consumer crosses the resource threshold, the server closes the
session with websocket `policy_error` "threshold exceeded" and returns
`rpcError(rpcSLOW_DOWN)`, with the source comment "FIX: This rpcError is
not delivered since the session was just closed"
(`src/xrpld/rpc/detail/ServerHandler.cpp:429-436`). An agent must treat
an abrupt WS close as the load-shedding signal and back off; waiting for
a `slowDown` envelope (code 10, HTTP 429) on that socket will hang.
Claims: C-10, C-14.

## F-05 (MEDIUM) — Load shedding is role-asymmetric and queue-depth based
Non-unlimited roles get `tooBusy` (code 9, HTTP 503) when the job queue
at client priority exceeds `maxJobQueueClients = 500`
(`src/xrpld/rpc/detail/Tuning.h:64`;
gate `src/xrpld/rpc/detail/RPCHandler.cpp:132-140`). ADMIN and
IDENTIFIED are unlimited (`src/xrpld/rpc/detail/Role.cpp:125-128`) and
bypass the gate entirely, so an agent sharing a node with admin traffic
can be shed while admin calls still succeed. Resource charges compound
this: a malformed RPC costs 100 vs 20 for a reference RPC, heavy RPC
3000, drop 6000 (`src/libxrpl/resource/Fees.cpp:33-44`) — malformed
agent traffic burns its own budget 5x faster than well-formed traffic.
Claims: C-06, C-10.

## F-06 (LOW) — Peer limits are connection-fatal, not envelope errors
Peer messages at or over 64 MiB (`maximiumMessageSize = megabytes(64)`,
`src/xrpld/overlay/Message.h:34`) on either wire or uncompressed size,
pings over 1 KiB including header (`Message.h:37`), and unnegotiated
compression are rejected in header parsing with `message_size` /
`protocol_error` (`src/xrpld/overlay/detail/ProtocolMessage.h:368-392`);
the source notes the connection may be dropped. There is no RPC-style
error envelope on the peer surface. Note the boundary is `>=` for peer
messages but `>` for the RPC request ceiling — an agent must not reuse
one comparison for both. Claims: C-07, C-12.

## F-07 (LOW) — Peer-count config is validated strictly, legacy key wins silently
`peers_in_max` must be ≤ 1000 and `peers_out_max` in [10, 1000], and
both must be configured together or startup throws
(`src/xrpld/core/detail/Config.cpp:545-577`). If legacy `peers_max` is
present, the in/out pair is ignored entirely
(`src/xrpld/core/Config.h:175-179`). An agent provisioning nodes must
not set both forms expecting them to combine. Claims: C-13.

## F-08 (LOW) — Error-table HTTP mapping is partial by design
67 of 71 error rows carry an explicit HTTP status; `actNotFound`,
`actMalformed`, `alreadyMultisig`, `alreadySingleSig` fall through to
the `ErrorInfo` default of HTTP 200
(`include/xrpl/protocol/ErrorCodes.h:188-222`). An agent or load
balancer keying retries/failover purely on HTTP status will treat those
four failures as successes; always inspect the error token in the body.
Claims: C-04.

## F-09 (LOW) — Two handler registration styles; sparse peer type values
72 commands sit in the static handler array; `ledger` and `version` are
new-style handlers registered via `addHandler<>()`
(`src/xrpld/rpc/detail/Handler.cpp:248-249`). Scraping only the array
undercounts the surface. Peer `MessageType` values are sparse (21 types
spanning 2..64); do not assume contiguity. Claims: C-01, C-15.

## F-10 (MEDIUM) — Flood duplicate ratio rises sharply with peer degree
Seeded topology model (`scripts/topology.py`, `outputs/topology.log`):
n=100 flood duplicate_ratio 0.918 at degree >=10, 0.959 at >=20,
0.983 at >=50, while mean_hops only improves 1.949 -> 1.343.
Partition side 67 exactly meets ceil(0.67*100)=67 quorum; sides
50/33 cannot. Model only: live relay suppression/gossip timing is
UNTESTABLE without a running overlay. Claims: C-20, C-21.
