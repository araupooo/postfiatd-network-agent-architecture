# Interface inventory (pinned source)

Upstream: postfiatd at commit `0085a1ff885d6a446369cf73a4430f75af22be55`. Every row carries the `file:line` of its declaration in that tree. Machine-readable form: `outputs/inventory.json`; extractor: `scripts/inventory.py`; unedited extractor output: `outputs/inventory.log`.

## RPC / WebSocket commands (74: 51 USER, 23 ADMIN)

| Command | Handler | Role | Condition | Source |
|---|---|---|---|---|
| `account_channels` | `doAccountChannels` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:92` |
| `account_currencies` | `doAccountCurrencies` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:87` |
| `account_info` | `doAccountInfo` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:86` |
| `account_lines` | `doAccountLines` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:91` |
| `account_nfts` | `doAccountNFTs` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:93` |
| `account_objects` | `doAccountObjects` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:94` |
| `account_offers` | `doAccountOffers` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:95` |
| `account_tx` | `doAccountTxJson` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:96` |
| `amm_info` | `doAMMInfo` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:97` |
| `blacklist` | `doBlackList` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:98` |
| `book_changes` | `doBookChanges` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:99` |
| `book_offers` | `doBookOffers` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:100` |
| `can_delete` | `doCanDelete` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:101` |
| `channel_authorize` | `doChannelAuthorize` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:102` |
| `channel_verify` | `doChannelVerify` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:103` |
| `connect` | `doConnect` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:104` |
| `consensus_info` | `doConsensusInfo` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:105` |
| `deposit_authorized` | `doDepositAuthorized` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:106` |
| `exclusion_info` | `doExclusionInfo` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:110` |
| `feature` | `doFeature` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:111` |
| `fee` | `doFee` | USER | NEEDS_CURRENT_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:112` |
| `fetch_info` | `doFetchInfo` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:113` |
| `gateway_balances` | `doGatewayBalances` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:114` |
| `get_aggregate_price` | `doGetAggregatePrice` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:116` |
| `get_counts` | `doGetCounts` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:115` |
| `ledger` | `LedgerHandler` | USER | NO_CONDITION | `src/xrpld/rpc/handlers/LedgerHandler.h:63` |
| `ledger_accept` | `doLedgerAccept` | ADMIN | NEEDS_CURRENT_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:120` |
| `ledger_cleaner` | `doLedgerCleaner` | ADMIN | NEEDS_NETWORK_CONNECTION | `src/xrpld/rpc/detail/Handler.cpp:124` |
| `ledger_closed` | `doLedgerClosed` | USER | NEEDS_CLOSED_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:128` |
| `ledger_current` | `doLedgerCurrent` | USER | NEEDS_CURRENT_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:129` |
| `ledger_data` | `doLedgerData` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:133` |
| `ledger_entry` | `doLedgerEntry` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:134` |
| `ledger_header` | `doLedgerHeader` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:135` |
| `ledger_request` | `doLedgerRequest` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:136` |
| `log_level` | `doLogLevel` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:137` |
| `logrotate` | `doLogRotate` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:138` |
| `manifest` | `doManifest` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:139` |
| `nft_buy_offers` | `doNFTBuyOffers` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:140` |
| `nft_sell_offers` | `doNFTSellOffers` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:141` |
| `noripple_check` | `doNoRippleCheck` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:142` |
| `owner_info` | `doOwnerInfo` | USER | NEEDS_CURRENT_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:143` |
| `path_find` | `doPathFind` | USER | NEEDS_CURRENT_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:145` |
| `peer_reservations_add` | `doPeerReservationsAdd` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:151` |
| `peer_reservations_del` | `doPeerReservationsDel` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:155` |
| `peer_reservations_list` | `doPeerReservationsList` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:159` |
| `peers` | `doPeers` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:144` |
| `ping` | `doPing` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:146` |
| `print` | `doPrint` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:147` |
| `random` | `doRandom` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:150` |
| `ripple_path_find` | `doRipplePathFind` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:163` |
| `server_definitions` | `doServerDefinitions` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:164` |
| `server_info` | `doServerInfo` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:168` |
| `server_state` | `doServerState` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:169` |
| `sign` | `doSign` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:170` |
| `sign_for` | `doSignFor` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:171` |
| `simulate` | `doSimulate` | USER | NEEDS_CURRENT_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:172` |
| `stop` | `doStop` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:173` |
| `submit` | `doSubmit` | USER | NEEDS_CURRENT_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:174` |
| `submit_multisigned` | `doSubmitMultiSigned` | USER | NEEDS_CURRENT_LEDGER | `src/xrpld/rpc/detail/Handler.cpp:175` |
| `subscribe` | `doSubscribe` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:198` |
| `transaction_entry` | `doTransactionEntry` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:179` |
| `tx` | `doTxJson` | USER | NEEDS_NETWORK_CONNECTION | `src/xrpld/rpc/detail/Handler.cpp:180` |
| `tx_history` | `doTxHistory` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:181` |
| `tx_reduce_relay` | `doTxReduceRelay` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:182` |
| `unl_list` | `doUnlList` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:183` |
| `unsubscribe` | `doUnsubscribe` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:199` |
| `validation_create` | `doValidationCreate` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:184` |
| `validator_info` | `doValidatorInfo` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:193` |
| `validator_list_sites` | `doValidatorListSites` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:189` |
| `validator_votes` | `doValidatorVotes` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:194` |
| `validators` | `doValidators` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:188` |
| `vault_info` | `doVaultInfo` | USER | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:195` |
| `version` | `VersionHandler` | USER | NO_CONDITION | `src/xrpld/rpc/handlers/Version.h:49` |
| `wallet_propose` | `doWalletPropose` | ADMIN | NO_CONDITION | `src/xrpld/rpc/detail/Handler.cpp:196` |

## Peer message types (21)

| MessageType | Value | Source |
|---|---|---|
| `mtMANIFESTS` | 2 | `include/xrpl/proto/ripple.proto:8` |
| `mtPING` | 3 | `include/xrpl/proto/ripple.proto:9` |
| `mtCLUSTER` | 5 | `include/xrpl/proto/ripple.proto:10` |
| `mtENDPOINTS` | 15 | `include/xrpl/proto/ripple.proto:11` |
| `mtTRANSACTION` | 30 | `include/xrpl/proto/ripple.proto:12` |
| `mtGET_LEDGER` | 31 | `include/xrpl/proto/ripple.proto:13` |
| `mtLEDGER_DATA` | 32 | `include/xrpl/proto/ripple.proto:14` |
| `mtPROPOSE_LEDGER` | 33 | `include/xrpl/proto/ripple.proto:15` |
| `mtSTATUS_CHANGE` | 34 | `include/xrpl/proto/ripple.proto:16` |
| `mtHAVE_SET` | 35 | `include/xrpl/proto/ripple.proto:17` |
| `mtVALIDATION` | 41 | `include/xrpl/proto/ripple.proto:18` |
| `mtGET_OBJECTS` | 42 | `include/xrpl/proto/ripple.proto:19` |
| `mtVALIDATORLIST` | 54 | `include/xrpl/proto/ripple.proto:20` |
| `mtSQUELCH` | 55 | `include/xrpl/proto/ripple.proto:21` |
| `mtVALIDATORLISTCOLLECTION` | 56 | `include/xrpl/proto/ripple.proto:22` |
| `mtPROOF_PATH_REQ` | 57 | `include/xrpl/proto/ripple.proto:23` |
| `mtPROOF_PATH_RESPONSE` | 58 | `include/xrpl/proto/ripple.proto:24` |
| `mtREPLAY_DELTA_REQ` | 59 | `include/xrpl/proto/ripple.proto:25` |
| `mtREPLAY_DELTA_RESPONSE` | 60 | `include/xrpl/proto/ripple.proto:26` |
| `mtHAVE_TRANSACTIONS` | 63 | `include/xrpl/proto/ripple.proto:27` |
| `mtTRANSACTIONS` | 64 | `include/xrpl/proto/ripple.proto:28` |

## Peer messages (28)

| Message | Source |
|---|---|---|
| `TMManifest` | `include/xrpl/proto/ripple.proto:38` |
| `TMManifests` | `include/xrpl/proto/ripple.proto:43` |
| `TMClusterNode` | `include/xrpl/proto/ripple.proto:53` |
| `TMLoadSource` | `include/xrpl/proto/ripple.proto:62` |
| `TMCluster` | `include/xrpl/proto/ripple.proto:69` |
| `TMLink` | `include/xrpl/proto/ripple.proto:75` |
| `TMPublicKey` | `include/xrpl/proto/ripple.proto:80` |
| `TMTransaction` | `include/xrpl/proto/ripple.proto:99` |
| `TMTransactions` | `include/xrpl/proto/ripple.proto:106` |
| `TMStatusChange` | `include/xrpl/proto/ripple.proto:125` |
| `TMProposeSet` | `include/xrpl/proto/ripple.proto:137` |
| `TMHaveTransactionSet` | `include/xrpl/proto/ripple.proto:160` |
| `TMValidatorList` | `include/xrpl/proto/ripple.proto:166` |
| `TMValidatorListCollection` | `include/xrpl/proto/ripple.proto:181` |
| `TMValidation` | `include/xrpl/proto/ripple.proto:188` |
| `TMEndpoints` | `include/xrpl/proto/ripple.proto:200` |
| `TMIndexedObject` | `include/xrpl/proto/ripple.proto:217` |
| `TMGetObjectByHash` | `include/xrpl/proto/ripple.proto:225` |
| `TMLedgerNode` | `include/xrpl/proto/ripple.proto:245` |
| `TMGetLedger` | `include/xrpl/proto/ripple.proto:267` |
| `TMLedgerData` | `include/xrpl/proto/ripple.proto:284` |
| `TMPing` | `include/xrpl/proto/ripple.proto:293` |
| `TMSquelch` | `include/xrpl/proto/ripple.proto:304` |
| `TMProofPathRequest` | `include/xrpl/proto/ripple.proto:315` |
| `TMProofPathResponse` | `include/xrpl/proto/ripple.proto:321` |
| `TMReplayDeltaRequest` | `include/xrpl/proto/ripple.proto:330` |
| `TMReplayDeltaResponse` | `include/xrpl/proto/ripple.proto:334` |
| `TMHaveTransactions` | `include/xrpl/proto/ripple.proto:341` |

## gRPC methods (4)

| Method | Source |
|---|---|---|
| `GetLedger` | `include/xrpl/proto/org/xrpl/rpc/v1/xrp_ledger.proto:19` |
| `GetLedgerEntry` | `include/xrpl/proto/org/xrpl/rpc/v1/xrp_ledger.proto:22` |
| `GetLedgerData` | `include/xrpl/proto/org/xrpl/rpc/v1/xrp_ledger.proto:25` |
| `GetLedgerDiff` | `include/xrpl/proto/org/xrpl/rpc/v1/xrp_ledger.proto:29` |

## Example-config ports

| Section | Port | Protocol | Source |
|---|---|---|---|
| `port_rpc_admin_local` | 5005 | http | `cfg/postfiatd-example.cfg:1443` |
| `port_peer` | 2559 | peer | `cfg/postfiatd-example.cfg:1449` |
| `port_ws_admin_local` | 6006 | ws | `cfg/postfiatd-example.cfg:1459` |
| `port_grpc` | 50051 | - | `cfg/postfiatd-example.cfg:1466` |
| `port_ws_public` | 6005 | wss | `cfg/postfiatd-example.cfg:1471` |

## API versions

- `apiBetaVersion` = 3 (`include/xrpl/protocol/ApiVersion.h:61`)
- `apiInvalidVersion` = 0 (`include/xrpl/protocol/ApiVersion.h:55`)
- `apiMaximumSupportedVersion` = 2 (`include/xrpl/protocol/ApiVersion.h:57`)
- `apiMinimumSupportedVersion` = 1 (`include/xrpl/protocol/ApiVersion.h:56`)

Roles: GUEST, USER, IDENTIFIED, ADMIN, PROXY, FORBID (`src/xrpld/rpc/Role.h:44`). Conditions: `NO_CONDITION` (`src/xrpld/rpc/detail/Handler.h:39`), `NEEDS_NETWORK_CONNECTION` (`src/xrpld/rpc/detail/Handler.h:40`), `NEEDS_CURRENT_LEDGER` (`src/xrpld/rpc/detail/Handler.h:41`), `NEEDS_CLOSED_LEDGER` (`src/xrpld/rpc/detail/Handler.h:42`).

## RPC error codes (71 table rows, 67 with explicit HTTP status; the rest default to HTTP 200)

| Code | Token | HTTP | Message | Source |
|---|---|---|---|---|
| 1 | `badSyntax` | 400 | Syntax error. | `src/libxrpl/protocol/ErrorCodes.cpp:65` |
| 2 | `json_rpc` | 500 | JSON-RPC transport error. | `src/libxrpl/protocol/ErrorCodes.cpp:84` |
| 3 | `forbidden` | 403 | Bad credentials. | `src/libxrpl/protocol/ErrorCodes.cpp:77` |
| 4 | `wrongNetwork` | 503 | Wrong network. | `src/libxrpl/protocol/ErrorCodes.cpp:99` |
| 6 | `noPermission` | 401 | You don't have permission for this command. | `src/libxrpl/protocol/ErrorCodes.cpp:100` |
| 7 | `noEvents` | 405 | Current transport does not support events. | `src/libxrpl/protocol/ErrorCodes.cpp:97` |
| 9 | `tooBusy` | 503 | The server is too busy to help you now. | `src/libxrpl/protocol/ErrorCodes.cpp:114` |
| 10 | `slowDown` | 429 | You are placing too much load on the server. | `src/libxrpl/protocol/ErrorCodes.cpp:106` |
| 11 | `highFee` | 402 | Current transaction fee exceeds your limit. | `src/libxrpl/protocol/ErrorCodes.cpp:78` |
| 12 | `notEnabled` | 501 | Not enabled in configuration. | `src/libxrpl/protocol/ErrorCodes.cpp:90` |
| 13 | `notReady` | 503 | Not ready to handle this request. | `src/libxrpl/protocol/ErrorCodes.cpp:92` |
| 14 | `amendmentBlocked` | 503 | Amendment blocked, need upgrade. | `src/libxrpl/protocol/ErrorCodes.cpp:56` |
| 15 | `noClosed` | 503 | Closed ledger is unavailable. | `src/libxrpl/protocol/ErrorCodes.cpp:94` |
| 16 | `noCurrent` | 503 | Current ledger is unavailable. | `src/libxrpl/protocol/ErrorCodes.cpp:95` |
| 17 | `noNetwork` | 503 | Not synced to the network. | `src/libxrpl/protocol/ErrorCodes.cpp:98` |
| 18 | `notSynced` | 503 | Not synced to the network. | `src/libxrpl/protocol/ErrorCodes.cpp:96` |
| 19 | `actNotFound` | 200 (default) | Account not found. | `src/libxrpl/protocol/ErrorCodes.cpp:53` |
| 21 | `lgrNotFound` | 404 | Ledger not found. | `src/libxrpl/protocol/ErrorCodes.cpp:87` |
| 22 | `lgrNotValidated` | 202 | Ledger not validated. | `src/libxrpl/protocol/ErrorCodes.cpp:88` |
| 23 | `masterDisabled` | 403 | Master key is disabled. | `src/libxrpl/protocol/ErrorCodes.cpp:89` |
| 29 | `txnNotFound` | 404 | Transaction not found. | `src/libxrpl/protocol/ErrorCodes.cpp:115` |
| 30 | `invalidHotWallet` | 400 | Invalid hotwallet. | `src/libxrpl/protocol/ErrorCodes.cpp:82` |
| 31 | `invalidParams` | 400 | Invalid parameters. | `src/libxrpl/protocol/ErrorCodes.cpp:81` |
| 32 | `unknownCmd` | 405 | Unknown method. | `src/libxrpl/protocol/ErrorCodes.cpp:116` |
| 33 | `noPathRequest` | 404 | No pathfinding request in progress. | `src/libxrpl/protocol/ErrorCodes.cpp:101` |
| 35 | `actMalformed` | 200 (default) | Account malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:52` |
| 36 | `alreadyMultisig` | 200 (default) | Already multisigned. | `src/libxrpl/protocol/ErrorCodes.cpp:54` |
| 37 | `alreadySingleSig` | 200 (default) | Already single-signed. | `src/libxrpl/protocol/ErrorCodes.cpp:55` |
| 40 | `badFeature` | 500 | Feature unknown or invalid. | `src/libxrpl/protocol/ErrorCodes.cpp:60` |
| 41 | `badIssuer` | 400 | Issuer account malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:61` |
| 42 | `badMarket` | 404 | No such market. | `src/libxrpl/protocol/ErrorCodes.cpp:62` |
| 43 | `badSecret` | 403 | Secret does not match account. | `src/libxrpl/protocol/ErrorCodes.cpp:63` |
| 44 | `badSeed` | 403 | Disallowed seed. | `src/libxrpl/protocol/ErrorCodes.cpp:64` |
| 45 | `channelMalformed` | 400 | Payment channel is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:66` |
| 46 | `channelAmtMalformed` | 400 | Payment channel amount is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:67` |
| 47 | `commandMissing` | 400 | Missing command entry. | `src/libxrpl/protocol/ErrorCodes.cpp:68` |
| 48 | `dstActMalformed` | 400 | Destination account is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:70` |
| 49 | `dstActMissing` | 400 | Destination account not provided. | `src/libxrpl/protocol/ErrorCodes.cpp:71` |
| 50 | `dstActNotFound` | 404 | Destination account not found. | `src/libxrpl/protocol/ErrorCodes.cpp:72` |
| 51 | `dstAmtMalformed` | 400 | Destination amount/currency/issuer is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:73` |
| 52 | `dstAmtMissing` | 400 | Destination amount/currency/issuer is missing. | `src/libxrpl/protocol/ErrorCodes.cpp:74` |
| 53 | `dstIsrMalformed` | 400 | Destination issuer is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:75` |
| 57 | `lgrIdxsInvalid` | 400 | Ledger indexes invalid. | `src/libxrpl/protocol/ErrorCodes.cpp:85` |
| 58 | `lgrIdxMalformed` | 400 | Ledger index malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:86` |
| 62 | `publicMalformed` | 400 | Public key is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:103` |
| 63 | `signingMalformed` | 400 | Signing of transaction is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:105` |
| 64 | `sendMaxMalformed` | 400 | SendMax amount malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:104` |
| 65 | `srcActMalformed` | 400 | Source account is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:107` |
| 66 | `srcActMissing` | 400 | Source account not provided. | `src/libxrpl/protocol/ErrorCodes.cpp:108` |
| 67 | `srcActNotFound` | 404 | Source account not found. | `src/libxrpl/protocol/ErrorCodes.cpp:109` |
| 68 | `delegateActNotFound` | 404 | Delegate account not found. | `src/libxrpl/protocol/ErrorCodes.cpp:110` |
| 69 | `srcCurMalformed` | 400 | Source currency is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:111` |
| 70 | `srcIsrMalformed` | 400 | Source issuer is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:112` |
| 71 | `malformedStream` | 400 | Stream malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:113` |
| 72 | `deprecated` | 400 | Use the new API or specify a ledger range. | `src/libxrpl/protocol/ErrorCodes.cpp:58` |
| 73 | `internal` | 500 | Internal error. | `src/libxrpl/protocol/ErrorCodes.cpp:79` |
| 74 | `notImpl` | 501 | Not implemented. | `src/libxrpl/protocol/ErrorCodes.cpp:91` |
| 75 | `notSupported` | 501 | Operation not supported. | `src/libxrpl/protocol/ErrorCodes.cpp:93` |
| 76 | `badKeyType` | 400 | Bad key type. | `src/libxrpl/protocol/ErrorCodes.cpp:59` |
| 77 | `dbDeserialization` | 502 | Database deserialization error. | `src/libxrpl/protocol/ErrorCodes.cpp:69` |
| 78 | `excessiveLgrRange` | 400 | Ledger range exceeds 1000. | `src/libxrpl/protocol/ErrorCodes.cpp:76` |
| 79 | `invalidLgrRange` | 400 | Ledger range is invalid. | `src/libxrpl/protocol/ErrorCodes.cpp:80` |
| 80 | `unlBlocked` | 503 | Validator list expired. | `src/libxrpl/protocol/ErrorCodes.cpp:57` |
| 92 | `objectNotFound` | 404 | The requested object was not found. | `src/libxrpl/protocol/ErrorCodes.cpp:102` |
| 93 | `issueMalformed` | 400 | Issue is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:83` |
| 94 | `oracleMalformed` | 400 | Oracle request is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:117` |
| 95 | `badCredentials` | 400 | Credentials do not exist, are not accepted, or have expired. | `src/libxrpl/protocol/ErrorCodes.cpp:118` |
| 96 | `transactionSigned` | 400 | Transaction should not be signed. | `src/libxrpl/protocol/ErrorCodes.cpp:119` |
| 97 | `domainMalformed` | 400 | Domain is malformed. | `src/libxrpl/protocol/ErrorCodes.cpp:120` |
| 98 | `entryNotFound` | 400 | Entry not found. | `src/libxrpl/protocol/ErrorCodes.cpp:121` |
| 99 | `unexpectedLedgerType` | 400 | Unexpected ledger type. | `src/libxrpl/protocol/ErrorCodes.cpp:122` |

## Limits (11)

| Limit | Value | Unit | Note | Source |
|---|---|---|---|---|
| `peer_max_message_size` | 67108864 | bytes | megabytes(64); reject at >= limit (ProtocolMessage.h) | `src/xrpld/overlay/Message.h:34` |
| `peer_max_ping_size` | 1024 | bytes | kilobytes(1); reject ping above limit incl. header | `src/xrpld/overlay/Message.h:37` |
| `rpc_max_request_size` | 1000000 | bytes | HTTP/WS request size ceiling in ServerHandler | `src/xrpld/rpc/detail/Tuning.h:66` |
| `rpc_max_job_queue_clients` | 500 | jobs | non-unlimited roles get rpcTOO_BUSY above this queue depth | `src/xrpld/rpc/detail/Tuning.h:64` |
| `rpc_max_pathfinds_in_progress` | 2 | pathfinds |  | `src/xrpld/rpc/detail/Tuning.h:62` |
| `rpc_max_pathfind_job_count` | 50 | jobs |  | `src/xrpld/rpc/detail/Tuning.h:63` |
| `ledger_data_binary_page_length` | 2048 | pages |  | `src/xrpld/rpc/detail/Tuning.h:69` |
| `ledger_data_json_page_length` | 256 | pages |  | `src/xrpld/rpc/detail/Tuning.h:72` |
| `overlay_max_tx_queue_size` | 10000 | transactions |  | `src/xrpld/overlay/ReduceRelayCommon.h:59` |
| `peers_in_max_ceiling` | 1000 | peers | config rejected above this | `src/xrpld/core/detail/Config.cpp:549` |
| `peers_out_max_range` | [10, 1000] | peers | config rejected outside range | `src/xrpld/core/detail/Config.cpp:559` |

## Resource charges (16)

| Charge | Value | Label | Source |
|---|---|---|---|---|
| `feeDrop` | 6000 | dropped | `src/libxrpl/resource/Fees.cpp:44` |
| `feeWarning` | 4000 | received warning | `src/libxrpl/resource/Fees.cpp:43` |
| `feeHeavyBurdenRPC` | 3000 | heavy RPC | `src/libxrpl/resource/Fees.cpp:37` |
| `feeHeavyBurdenPeer` | 2000 | heavy peer request | `src/libxrpl/resource/Fees.cpp:41` |
| `feeInvalidSignature` | 2000 | invalid signature | `src/libxrpl/resource/Fees.cpp:28` |
| `feeMalformedData` | 2000 | malformed data | `src/libxrpl/resource/Fees.cpp:31` |
| `feeInvalidData` | 400 | invalid data | `src/libxrpl/resource/Fees.cpp:30` |
| `feeMediumBurdenRPC` | 400 | medium RPC | `src/libxrpl/resource/Fees.cpp:36` |
| `feeModerateBurdenPeer` | 250 | moderate peer request | `src/libxrpl/resource/Fees.cpp:40` |
| `feeMalformedRequest` | 200 | malformed request | `src/libxrpl/resource/Fees.cpp:26` |
| `feeUselessData` | 150 | useless data | `src/libxrpl/resource/Fees.cpp:29` |
| `feeExceptionRPC` | 100 | exceptioned RPC | `src/libxrpl/resource/Fees.cpp:35` |
| `feeMalformedRPC` | 100 | malformed RPC | `src/libxrpl/resource/Fees.cpp:33` |
| `feeReferenceRPC` | 20 | reference RPC | `src/libxrpl/resource/Fees.cpp:34` |
| `feeRequestNoReply` | 10 | unsatisfiable request | `src/libxrpl/resource/Fees.cpp:27` |
| `feeTrivialPeer` | 1 | trivial peer request | `src/libxrpl/resource/Fees.cpp:39` |

## Gating / failure sites

| Site | Source |
|---|---|
| `too_busy_gate` | `src/xrpld/rpc/detail/RPCHandler.cpp:139` |
| `command_missing_gate` | `src/xrpld/rpc/detail/RPCHandler.cpp:145` |
| `admin_gate` | `src/xrpld/rpc/detail/RPCHandler.cpp:166` |
| `no_permission_gate` | `src/xrpld/rpc/detail/RPCHandler.cpp:167` |
| `condition_gate_call` | `src/xrpld/rpc/detail/RPCHandler.cpp:169` |
| `amendment_blocked_gate` | `src/xrpld/rpc/detail/Handler.h:85` |
| `expired_validator_list_gate` | `src/xrpld/rpc/detail/Handler.h:91` |
| `not_synced_gate` | `src/xrpld/rpc/detail/Handler.h:102` |
| `ws_slow_down_gate` | `src/xrpld/rpc/detail/ServerHandler.cpp:435` |
| `ws_forbidden_gate` | `src/xrpld/rpc/detail/ServerHandler.cpp:485` |
| `ws_malformed_charge` | `src/xrpld/rpc/detail/ServerHandler.cpp:467` |
| `request_size_gate` | `src/xrpld/rpc/detail/ServerHandler.cpp:343` |
| `peer_message_size_gate` | `src/xrpld/overlay/detail/ProtocolMessage.h:372` |
| `peer_ping_size_gate` | `src/xrpld/overlay/detail/ProtocolMessage.h:389` |
| `unlimited_roles` | `src/xrpld/rpc/detail/Role.cpp:127` |
