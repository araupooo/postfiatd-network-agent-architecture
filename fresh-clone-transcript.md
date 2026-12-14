# Fresh-clone reproduction transcript

Method: pack copied to a clean directory (`/tmp/fresh-pack`, no `.git`,
no caches), commands run there with Python 3.12 stdlib only. Inventory
re-extraction reads postfiatd at pinned commit
`0085a1ff885d6a446369cf73a4430f75af22be55`; CI performs the same steps
from a fresh clone of `https://github.com/postfiatorg/postfiatd.git`.

```sh
cp -r <pack> /tmp/fresh-pack
cd /tmp/fresh-pack
python3 scripts/run_checks.py > /tmp/fc-checks.log; echo exit=$?
# exit=0
diff outputs/checks.log /tmp/fc-checks.log
# byte-identical; SUMMARY pass=79 fail=0 untestable=4
python3 scripts/topology.py > /tmp/fc-topo.log; echo exit=$?
# exit=0
diff outputs/topology.log /tmp/fc-topo.log
# byte-identical; SUMMARY topology_fail=0
python3 scripts/inventory.py <postfiatd-at-0085a1f> /tmp/fresh-inventory.json > /tmp/fresh-inventory.log; echo exit=$?
# exit=0, byte-identical diffs vs outputs/inventory.json/.log
python3 scripts/verify_digests.py; echo exit=$?
# exit=0 (all SHA256SUMS entries OK; PRIMARY_DIGEST printed in full)
```

SHA-256 of committed evidence outputs (full 64-char hex):

```
1bee6ed4f21f201144f6f919b4f988f7c1991640cd34c3758fc1e5946a97fea2  outputs/checks.log
dd328c10c91431fcb7084bd79e51c03a4c46b715979f04911d0d9e344f979561  outputs/topology.log
cdd538c035abdea550ac0f9c271eb1a5ce6bcbd9b84bfc5ae899daaf92bce723  outputs/inventory.json
8c7202b3c5f2010c513fbc7a035c26672d1298624ad00982c01becf9a5499f11  outputs/inventory.log
```

Primary digest = SHA-256 of the `SHA256SUMS` file itself, recorded in
`manifest.json`, printed by `scripts/verify_digests.py`, deliberately
not embedded here (this file is covered by `SHA256SUMS`).
