# Random-sample battery: the draw (release record)

**Dated release record, December 4, 2026 (R+1).** This is not a forecast entry: it is filed outside `registry/entries/` and starts no registry clock. Rules: `registry/battery/SAMPLING-FRAME.md`; procedure: `registry/battery/draw.py`.

## Seed block

The registered seed is the block of lowest height in the best chain whose header timestamp is at or after 00:00:00 UTC on R+1 (R = 2026-12-03), read after at least 6 confirmations, its hash in standard display hex.

| | |
|---|---|
| Height | **978677** |
| Hash | `000000000000000000016d2779c608b2f8645cb13edf85db662850f6f685f26e` |
| Header timestamp | 1796342444 (2026-12-04 00:00:44 UTC) |
| Previous block | 978676, `000000000000000000012d75c44f9480e004d2dcecd9b18296e1d68e12f8d3aa`, timestamp 1796342080 (2026-12-03 23:54:40 UTC) |
| Confirmations when read | more than 100 (read December 4, 2026, about 21 hours after the block) |

**Rule check.** The header timestamps of blocks 978662–978676 were read (mempool.space API, December 4, 2026) and all are before 00:00:00 UTC on December 4 (latest: 978676 at 23:54:40). Block 978677 is the first at or after that instant. For a lower block to qualify, its timestamp would have to run more than an hour and a half ahead of every one of the fifteen blocks that followed it. Anyone can check the heights, hashes and timestamps on any block explorer.

## Integrity check

`draw.py` was run from the released v1.0.0 archive. Before drawing, it verified the frozen frame:

- `frame.csv` SHA-256 `3f200734053bedae54b7d07176a327df0ee2b1a04bc532e0db02df95b2e69d4f` (159 eligible rows), as registered in `registry/RELEASE-ARTIFACTS.md`
- `draw.py` SHA-256 `9d158ce60aaddaf5f9d21ee0ce3340ade6d3f5c1697a0d3b189e02829ee3fa9f`

To reproduce: `python3 registry/battery/draw.py 000000000000000000016d2779c608b2f8645cb13edf85db662850f6f685f26e`

## Result (verbatim output of draw.py)

The first 10 rows are the battery. The reserve sequence is used only under the replacement rule (a demonstrated E1–E5 misclassification, never data poverty). PED must call every battery case.

```
seed block hash: 000000000000000000016d2779c608b2f8645cb13edf85db662850f6f685f26e
frame sha256:    3f200734053bedae54b7d07176a327df0ee2b1a04bc532e0db02df95b2e69d4f  (159 eligible rows)

BATTERY
   1. rank   9  Binance Coin
   2. rank 103  Aragon
   3. rank 181  AdEx Network
   4. rank  47  Decred
   5. rank 150  Ankr
   6. rank 190  xDai
   7. rank 133  Storj
   8. rank 166  Ark
   9. rank 110  Chiliz
  10. rank 174  Nexalt

RESERVE SEQUENCE (replacement rule only)
  R1   rank 146  Komodo
  R2   rank 128  Kleros
  R3   rank  44  Zcash
  R4   rank 138  Steem
  R5   rank  40  yearn.finance
  R6   rank  75  THORChain
  R7   rank 129  BitShares
  R8   rank  89  Lisk
  R9   rank 123  Helium
  R10  rank  93  Horizen
  R11  rank 135  Kava.io
  R12  rank  52  DigiByte
  R13  rank 149  Keep3rV1
  R14  rank 160  Alpha Finance Lab
  R15  rank 116  Nervos Network
  R16  rank 107  Ravencoin
  R17  rank  30  Neo
  R18  rank  98  Holo
  R19  rank  19  NEM
  R20  rank 132  Syntropy
  R21  rank 105  Enjin Coin
  R22  rank  87  Ocean Protocol
  R23  rank 169  Stratis
  R24  rank  34  Huobi Token
  R25  rank  63  BitTorrent
  R26  rank 186  LTO Network
  R27  rank 179  Syscoin
  R28  rank 147  Serum
  R29  rank  39  Zilliqa
  R30  rank  53  OMG Network
  R31  rank 156  Polymath
  R32  rank  35  Filecoin
  R33  rank 162  Hive
  R34  rank 113  Matic Network
  R35  rank 125  Unibright
  R36  rank 168  Melon
  R37  rank  84  Celo
  R38  rank  68  ICON
  R39  rank 106  Balancer
  R40  rank 200  Super Zero Protocol
  R41  rank 120  Kin
  R42  rank 130  Golem
  R43  rank 152  OriginTrail
  R44  rank  43  Compound
  R45  rank   8  Cardano
  R46  rank  78  Siacoin
  R47  rank 142  TomoChain
  R48  rank 177  Harmony
  R49  rank  18  TRON
  R50  rank  32  Synthetix
  R51  rank 122  Bytom
  R52  rank 193  Nimiq
  R53  rank 154  FunFair
  R54  rank 153  JUST
  R55  rank 134  Injective Protocol
  R56  rank 163  SingularityNET
  R57  rank 124  1inch
  R58  rank 100  Gnosis
  R59  rank 131  Divi
  R60  rank  64  Reserve Rights
  R61  rank  73  Qtum
  R62  rank 144  Oasis Network
  R63  rank  21  Tezos
  R64  rank 167  Haven Protocol
  R65  rank  31  Aave
  R66  rank  67  NEAR Protocol
  R67  rank  56  Elrond
  R68  rank 189  Populous
  R69  rank 145  Civic
  R70  rank  94  Band Protocol
  R71  rank 143  DFI.Money
  R72  rank 170  Everipedia
  R73  rank 109  Numeraire
  R74  rank 175  Fetch.ai
  R75  rank 187  DIA
  R76  rank  48  Waves
  R77  rank 104  Decentraland
  R78  rank 185  IRISnet
  R79  rank  10  Chainlink
  R80  rank  65  Ren
  R81  rank 126  Ardor
  R82  rank  37  IOTA
  R83  rank 140  iExec RLC
  R84  rank  41  Maker
  R85  rank  57  The Graph
  R86  rank  33  Revain
  R87  rank 161  Electroneum
  R88  rank 108  Curve DAO Token
  R89  rank 172  Pundi X
  R90  rank  55  Ontology
  R91  rank  26  Dogecoin
  R92  rank 194  SOLVE
  R93  rank  70  Avalanche
  R94  rank  88  Theta Fuel
  R95  rank  50  UMA
  R96  rank 178  ShareToken
  R97  rank  83  ABBC Coin
  R98  rank 141  TrustSwap
  R99  rank 184  Handshake
  R100 rank 199  Ultra
  R101 rank 171  ReddCoin
  R102 rank  17  THETA
  R103 rank  27  Cosmos
  R104 rank 119  Arweave
  R105 rank 198  Aion
  R106 rank 191  QuarkChain
  R107 rank 165  Energi
  R108 rank  91  Verge
  R109 rank  16  Monero
  R110 rank 195  Firo
  R111 rank 121  Orchid
  R112 rank 159  Wanchain
  R113 rank  38  Ethereum Classic
  R114 rank 101  CyberVein
  R115 rank  80  Energy Web Token
  R116 rank   5  XRP
  R117 rank 118  IOST
  R118 rank 188  GateToken
  R119 rank 158  WAX
  R120 rank 197  Tellor
  R121 rank  71  Ampleforth
  R122 rank 102  Status
  R123 rank 139  Velas
  R124 rank  46  Kusama
  R125 rank  85  Kyber Network
  R126 rank 148  aelf
  R127 rank  77  Hedera Hashgraph
  R128 rank 117  DxChain Token
  R129 rank   4  Litecoin
  R130 rank 155  LBRY Credits
  R131 rank  14  Stellar
  R132 rank  20  VeChain
  R133 rank  49  Algorand
  R134 rank 183  IoTeX
  R135 rank  36  Dash
  R136 rank  92  HedgeTrade
  R137 rank 164  Fantom
  R138 rank  76  Nano
  R139 rank  95  MaidSafeCoin
  R140 rank  66  0x
  R141 rank   6  Polkadot
  R142 rank  86  NXM
  R143 rank 114  MonaCoin
  R144 rank 176  Power Ledger
  R145 rank  61  Loopring
  R146 rank  60  Basic Attention Token
  R147 rank  97  Quant
  R148 rank  81  Augur
  R149 rank  96  Bancor
```
