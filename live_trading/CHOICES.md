# Choices in the trading program that change fills or costs

*Written 2027-01-01 for Diego. State of the program for Monday 4 January; every line was read from the code (`settings.py`, `engine.py`). "Backtest" is the
research engine that gave the 15 alphas their results. A normal day's move is the stock's daily volatility. Dollars are for $100,000 of capital.*

## Where the program differs from the backtest

| # | What | Backtest | Program | What it costs or changes |
|---|---|---|---|---|
| 1 | Entry in the opening auction | takes the auction's price, whatever it is | limit at one normal day's move (1 to 4%) from the price of the decision | on 2012-2021 up to 12% of a trade's gross profit: EV39 12%, EV129 and LL21 8%, the others under 2%. At a quarter of a day's move it would be 16 to 36% |
| 2 | What the opening auction doesn't fill | does not exist | still wanted until about 09:35, at the same limit and never dearer than the opening price, then given up | more fills; some are trades that only fill because the price falls back |
| 3 | Entry during the day | average price of three minutes | three limit orders, a minute apart, at most a quarter of a day's move (0.25 to 1%) from the price of the decision | EV110, SH-02 and LD-12 within 2 bp of the backtest, EV34 5 bp worse |
| 4 | Exit at the close | closing auction | paper: limits near the bid or ask from 15:50 (your decision of 1 January 2027, below). Real account: the closing auction, with a limit only against senseless prices (20 to 50%) | on paper up to ten minutes of market movement; none with a real auction |
| 5 | Hedge at the open | same auction as the stock; for limit orders (L-04, UD-03) once they are filled | follows the stock's fill, from 10 seconds after the bell, at the bid or ask | the first minutes are not hedged; on 31 December -$12 over 20 trades for all hedge differences |
| 6 | Hedge at the close | closing auction | 15:57 at the bid or ask, because paper doesn't fill funds in the auction | up to three minutes of market movement. To be switched to the auction for a real account |
| 7 | News just before the open | known by 09:25 | news published until 09:27:00 still counts; marked `late` | extra trades that no backtest covers |
| 8 | A news event of the day seen late | always in time | not traded if more than 10 minutes old | a few missed trades after an outage |
| 9 | Worst day | no stop | no new positions after a loss of 2% of the capital ($2,000) in a day | the backtest had no such day |

## The same as in the backtest

- One trade: at most $2,500, less for a wild stock, times the weight of its alpha. One stock and side: at most $5,000.
- No new trades on days that close at 13:00. (The program sells what is due there from 12:50 at limits, not in the auction.)
- At most 5% of a stock's usual auction and 10% of the volume of the minutes traded in.
- L-04 and UD-03 have limits of their own, which are part of the idea. They count with 80% of their dollars when the room is shared out, since many don't fill.

## Orders without a limit

The program refuses them. One exception is left: the emergency command `kill --flatten`, which a person has to type, has Alpaca close everything at the market.

## Decided on 1 January 2027: how the paper account leaves at the close

- **Closing auction** (not on paper): like the backtest. But Alpaca's paper account only imitates auctions. On 31 December it gave back 12 of 15
  opening orders without a limit. At the close we would learn that after 16:00, and would hold those stocks over the weekend or night without a hedge. Two stocks are
  all we have seen at the close on paper (23 December): both filled.
- **Limits near the bid or ask from 15:50** (chosen; `TIMES.exits_auction = False`): nearly sure to be out by 16:00 and the hedge stays until then. The price is up to ten minutes away from the
  backtest's. On 31 December, the day this was used, the exits cost $12 more than our own model on 20 trades.

For a real account both settings change back: `exits_auction = True` and `hedges_close = None`. Until then our orders for the closing auction are not tested at a broker.
