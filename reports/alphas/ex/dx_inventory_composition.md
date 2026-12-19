# dx_inventory_composition

Inventory composition: (change in raw materials + work in process) minus (change in finished goods) over q quarters, over TTM COGS [q=4, rank].

Family D, catalogue idea FN6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 146% / 12% / 29% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / -0.78% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 29% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.12** | 0.10 | -0.05 | 0.06 |
| unsmoothed (h0) | 0.13 | 0.12 | 0.10 | -0.05 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.04 | 0.07 | 0.04 | -0.06 | 0.01 | 0.21 | 0.12 | 0.06 | -0.00 | -0.10 | -0.12 | -0.09 | -0.09 | 0.10 | 0.07 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.13 | -0.45% | 0.45% | 3.6% |
| 2 | -0.25 | 0.06 | -0.50% | 0.38% | 3.0% |
| 5 | -0.29 | 0.01 | -0.58% | 0.36% | 2.9% |
| 10 | -0.32 | -0.03 | -0.66% | 0.34% | 2.7% |
| 20 | -0.35 | -0.06 | -0.71% | 0.33% | 2.6% |
| 40 | -0.36 | -0.08 | -0.74% | 0.31% | 2.5% |
| 60 | -0.34 | -0.08 | -0.72% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.02 | 0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.03 | -0.04 | -0.04 | -0.03 | -0.04 | -0.03 | -0.03 | -0.02 | -0.03 | -0.03 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.80 | 0.43 | 0.80 | 0.43 | 0.80 | 0.43 |
| 2013 | 0.15 | 0.36 | -0.06 | 0.36 | -0.06 | 0.36 | -0.06 |
| 2014 | -0.16 | 0.12 | -0.28 | 0.12 | -0.28 | 0.12 | -0.28 |
| 2015 | -0.01 | 0.04 | -0.35 | 0.04 | -0.35 | 0.04 | -0.35 |
| 2016 | -0.18 | -1.21 | -1.58 | -1.21 | -1.58 | -1.21 | -1.58 |
| 2017 | -0.19 | -1.35 | -1.76 | -1.35 | -1.76 | -1.35 | -1.76 |
| 2018 | 0.49 | 0.96 | 0.61 | 0.96 | 0.61 | 0.96 | 0.61 |
| 2019 | 0.04 | -0.20 | -0.57 | -0.20 | -0.57 | -0.20 | -0.57 |
| 2020 | -0.06 | 0.43 | 0.17 | 0.43 | 0.17 | 0.43 | 0.17 |
| 2021 | 0.08 | 0.87 | 0.54 | 0.87 | 0.54 | 0.87 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 146% of the gross P&L (12% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.20% against 0.25%).
- Against the market: long side 1.03% a year (Sharpe 0.42), short side -0.78% (Sharpe -0.36; positive = its names lagged the market); long share 412%. Raw: long 8.90%, short -8.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.04% | -0.03 | 0.35 |
| mid | -26% | -0.06% | -0.05 | 0.31 |
| high | 140% | 0.35% | 0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GBX@2004-01-02 | GBX | -0.113% | -45.0% | 2306 |
| SOLR@2008-07-24 |  | -0.108% | -43.1% | 404 |
| TSLA@2010-06-29 | TSLA | 0.098% | 38.9% | 2456 |
| MTW@2004-01-02 | MTW | -0.092% | -36.8% | 2371 |
| CLF@2004-01-02 | CLF | -0.083% | -33.0% | 2186 |
| SGEN@2004-01-02 | SGEN | 0.081% | 32.1% | 2045 |
| SEDG@2015-03-26 | SEDG | 0.077% | 30.5% | 1449 |
| MU@2004-01-02 | MU | 0.073% | 29.1% | 2517 |
| PLT@2004-01-02 | POLY | 0.071% | 28.5% | 2415 |
| BE@2018-07-25 | BE | 0.069% | 27.7% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00283 | 170.8% | 0.4840% | 19.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00351 | 130.0% | 0.4561% | 18.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00406 | 82.2% | 0.3338% | 13.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00320 | 92.5% | 0.2955% | 11.8% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00382 | -73.5% | 0.2809% | 11.2% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00299 | 92.8% | -0.2778% | -11.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00283 | -92.8% | -0.2621% | -10.5% | yes |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00438 | -58.1% | 0.2541% | 10.1% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.00466 | 54.5% | -0.2538% | -10.1% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | -0.00401 | 58.7% | -0.2354% | -9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.05 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **85,479**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
