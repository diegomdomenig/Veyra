# Design of the paper trading system

*Research agents looking for trade ideas: stop here, like in HANDOFF.md.*

`HANDOFF.md` says what to build and why. This file says how the parts fit. The rules of its sections 8 and 9
apply to all of it.

## Parts (`live_trading/veyra_live/`)

| File | Job |
|---|---|
| `settings.py` | Paths, sizes, hard limits, clock times. Knows only the paper address |
| `model.py` | The types the parts exchange; event time to session minute |
| `decide.py` | The insider rules (EV111, EV110) as pure functions |
| `edgar.py` | New Form 4 filings from EDGAR → `InsiderBuy` |
| `news.py` | Benzinga articles, 8-Ks and results times → `NewsEvent` |
| `decide_news.py` | The news rules (EV122, EV39, EV12, LL58) as pure functions |
| `norms.py` | Daily norms of the universe and ETFs → `Norm`, one file per session |
| `prices.py` | Live prices from Massive |
| `broker.py` | The broker interface and its Alpaca version. Nothing else talks to the broker |
| `guard.py` | Hard limits and the kill switch, around the broker |
| `journal.py` | SQLite record of decisions, lots, orders and fills; state after a restart comes from it |
| `engine.py` | The one-minute loop |
| `replay.py` | Runs `decide.py` on 2012-2021 and compares with the research engine's trades |
| `probe.py` | Connection and order-type tests (handoff steps 1 and 2) |

## Principles

- **The runtime imports nothing from `veyra`.** Other agents edit it while we trade. Offline tools (`norms.py`'s
  build, `replay.py`) may import it, never change it.
- **Own environment:** `.venv-live`, made from the same lock file.
- **Own data:** everything is written under `data/live/`. The shared tables are read only.
- **2024-2026:** prices and volumes are read for the daily norms only. No rule runs on past sessions of
  those years; live sessions from now on are the exception.
- **Polling, not streams.** A one-minute loop asks for the current state. A missed message cannot leave us wrong.
- **Orders are written down before they are sent,** under an id that follows from the decision. After a
  timeout or a restart the order is looked up by that id.
- **Lots and orders:** a *lot* is one exit of one decision (EV110 has two). An *order* is one symbol at one
  moment and may serve several lots; its fills are shared out. Hedges are one net order per ETF and moment.
- **Times** are aware datetimes in UTC, shown in New York time.
