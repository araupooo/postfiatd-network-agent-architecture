# postfiatd network architecture and agent-integration evidence pack

Which postfiatd RPC and peer interfaces can an agent use, what are their
limits, and how do they fail? Source-cited inventory plus deterministic,
node-free conformance and negative tests, pinned to one upstream commit.

## Pinned upstream

- Repository: `https://github.com/postfiatorg/postfiatd.git`
- Commit: `0085a1ff885d6a446369cf73a4430f75af22be55`
  (verified with `git rev-parse HEAD` before extraction; every
  `file:line` citation is in that tree)
- Scope: RPC/WebSocket command table, peer `MessageType`/`TM*` protocol,
  gRPC service, example-config ports, API versions, RPC error-code
  table, role/condition gating, size/queue/peer-count limits, and
  resource charges. No node binary was run; live behaviour is labelled
  UNTESTED/UNSUPPORTED, never inferred.
- Toolchain: Python 3.12, standard library only. No network needed for
  the checks; network is needed only to re-extract the inventory from a
  fresh upstream clone (CI does this at the pinned commit).

## Headline results (executed, see `outputs/checks.log`)

- 74 RPC/WS commands: 51 USER, 23 ADMIN; 11 condition-gated.
- 21 peer message types, 28 `TM*` messages, 4 gRPC methods, 5 ports.
- 71 RPC error rows with code/token/HTTP mapping (67 explicit HTTP,
  4 default HTTP 200).
- Limits: RPC request ≤ 1,000,000 bytes; peer message < 64 MiB; ping
  ≤ 1 KiB; `tooBusy` shedding above 500 queued client jobs for
  non-unlimited roles; peer-count config in ≤ 1000, out ∈ [10, 1000].
- Harness: 79 PASS, 0 FAIL, 4 UNTESTABLE (live-node surfaces).
- Topology simulation (seeded model, `outputs/topology.log`): n=100
  flood full reach at degree >=10/20/50, duplicate_ratio
  0.918/0.959/0.983, mean_hops 1.949/1.717/1.343; partition side
  67 reaches 67% quorum, sides 50/33 do not; churn removal
  10/30/50% keeps reach_ratio 1.000 in-model. Live gossip UNTESTABLE.

## Reproduce

```sh
python3 scripts/run_checks.py        # conformance + negative tests
python3 scripts/topology.py          # topology/partition/churn model
python3 scripts/verify_digests.py    # SHA256SUMS, full 64-hex digests
git clone https://github.com/postfiatorg/postfiatd.git /tmp/postfiatd
git -C /tmp/postfiatd checkout 0085a1ff885d6a446369cf73a4430f75af22be55
python3 scripts/inventory.py /tmp/postfiatd /tmp/inventory.json
diff outputs/inventory.json /tmp/inventory.json
```

## Layout

- `interface-inventory.md` — every command/message/error/limit with
  `file:line` source
- `capability-matrix.md` — SUPPORTED / UNSUPPORTED / UNTESTED per
  capability, plus all harness verdicts
- `findings.md` — severity-ranked findings F-01..F-10
- `claim-evidence-index.md` — every claim labelled SOURCE / HARNESS /
  UNSUPPORTED
- `scripts/` — `inventory.py` (extractor), `gate.py` (source-derived
  failure model), `client.py` (reference agent client),
  `run_checks.py` (harness), `topology.py`, `verify_digests.py`
- `outputs/` — unedited `inventory.json`, `inventory.log`, `checks.log`, `topology.log`
- `fresh-clone-transcript.md` — clean-copy reproduction transcript
- `SHA256SUMS`, `manifest.json` — integrity manifest. **Primary digest
  = SHA-256 of the `SHA256SUMS` file itself** (full 64-char hex),
  recorded in `manifest.json` and printed by `scripts/verify_digests.py`.

## Published links

- Repository: https://github.com/araupooo/postfiatd-network-agent-architecture
- Raw evidence (checks log): https://raw.githubusercontent.com/araupooo/postfiatd-network-agent-architecture/main/outputs/checks.log
- Raw evidence (inventory): https://raw.githubusercontent.com/araupooo/postfiatd-network-agent-architecture/main/outputs/inventory.json
- Raw evidence (topology): https://raw.githubusercontent.com/araupooo/postfiatd-network-agent-architecture/main/outputs/topology.log
- Claim-evidence index: https://raw.githubusercontent.com/araupooo/postfiatd-network-agent-architecture/main/claim-evidence-index.md
- Fresh-clone transcript: https://raw.githubusercontent.com/araupooo/postfiatd-network-agent-architecture/main/fresh-clone-transcript.md
- SHA-256 manifest: https://raw.githubusercontent.com/araupooo/postfiatd-network-agent-architecture/main/SHA256SUMS
- Clean-runner CI run: https://github.com/araupooo/postfiatd-network-agent-architecture/actions
