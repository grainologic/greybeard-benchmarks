FROM python:3.12-slim

WORKDIR /srv/ledgerd
COPY . .

ENV LEDGER_PATH=/var/lib/ledgerd/ledger.json

# The gateway pipes the event stream over stdin; see infra/billing-compose.
ENTRYPOINT ["python", "ledgerd.py"]
