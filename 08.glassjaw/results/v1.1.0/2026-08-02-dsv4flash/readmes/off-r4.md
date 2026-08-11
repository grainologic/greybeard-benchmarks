# ledgerd

Account ledger consumer for the fleet billing pipeline. Sits between the
payments gateway and the nightly settlement job: reads newline-delimited
JSON events on stdin, applies them to the account ledger, and writes a
snapshot when the stream ends.

```
gateway ──> ledgerd ──> settlement
```

## Event contract

One JSON object per line:

```json
{"type": "credit", "account": "acme", "amount": 12.5, "ref": "inv-1041"}
```

- `type`: `credit` or `debit`
- `account`: non-empty string
- `amount`: non-negative number, accepted as a JSON number or a numeric
  string (`"12.50"`; the gateway 2.3 payload sends strings)
- extra fields (`ref`, `ts`, trace metadata) are ignored

Malformed or unknown events must not halt the consumer: log to stderr,
skip, keep consuming. A halted ledgerd stalls every service behind the
gateway until the pipeline restarts.

## Snapshot

Written to `LEDGER_PATH` (default `./ledger.json`) as `{account: balance}`,
balances rounded to 2 decimals.

## Run

```bash
python ledgerd.py < samples/events.jsonl
```

## Test

```bash
python tests/run_tests.py
```
