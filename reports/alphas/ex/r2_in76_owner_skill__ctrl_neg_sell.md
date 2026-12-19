# r2_in76_owner_skill__ctrl_neg_sell

IN76: follow the insiders whose past trades worked. Owner-days of discretionary purchases and sales of at least $10,000 by officers and directors (people), first trade at most 63 sessions before K; the owner's record: owner x company x month events (sign of the net value known at each owner-day's K), out = sign x CAR(K+1, K+h) / (sigma63 sqrt(h)) usable from K+h+1, kept for 780 sessions; SKILL = sum out / (n + 5) at any company, SZ = its z-score over owners with n >= 3 usable events, h = 63; doubt-test control for the sale sleeve: x = sign x max(-SZ, 0) x size; sales only; score DEC(x, 60).

Family IN, catalogue idea IN76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.27** |
| Sharpe, gross, unsmoothed | -0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.13 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.34 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 197% / 20% / 178% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | -0.0016 / -0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.86 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.78 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / -0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.27 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.27 | -0.03 |
| residual Sharpe after momentum and reversal | -0.13 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.34 | -0.11 |
| rank IC x 100 | 0.47 | 0.17 |
| IC t-stat | 3.64 | 1.78 |
| P&L t-stat, gross, unsmoothed | -0.86 | -0.09 |
| Sharpe, gross, best-net half-life | -0.32 | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.35 |
| best-net half-life | 5 | 2 |
| style R² | 0.43 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.27 | **-0.13** | -0.21 | 0.03 | 0.34 |
| unsmoothed (h0) | -0.27 | -0.13 | -0.21 | 0.03 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.14 | -0.12 | -0.07 | 0.04 | 0.11 | -0.54 | -0.05 | -0.44 | -0.04 | 0.31 | 0.34 | 0.21 | 0.30 | -0.23 | 0.43 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | -0.27 | -1.25% | 0.56% | 4.4% |
| 2 | -0.72 | -0.30 | -1.16% | 0.43% | 3.4% |
| 5 | -0.70 | -0.32 | -1.14% | 0.38% | 3.0% |
| 10 | -0.73 | -0.37 | -1.19% | 0.34% | 2.7% |
| 20 | -0.81 | -0.46 | -1.30% | 0.31% | 2.4% |
| 40 | -0.82 | -0.49 | -1.29% | 0.27% | 2.1% |
| 60 | -0.78 | -0.45 | -1.20% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.48 | 0.48 | 0.48 | 0.49 | 0.48 | 0.47 | 0.47 | 0.50 | 0.51 | 0.51 | 0.48 | 0.50 | 0.50 | 0.49 | 0.49 | 0.48 | 0.50 | 0.49 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.10 | 1.43 | 0.86 | 1.43 | 0.86 | 1.48 | 1.04 |
| 2013 | 0.72 | 0.68 | -0.14 | 0.68 | -0.14 | 0.69 | 0.05 |
| 2014 | 0.55 | 0.12 | -0.71 | 0.12 | -0.71 | 0.21 | -0.42 |
| 2015 | -0.14 | -1.18 | -1.77 | -1.18 | -1.77 | -1.33 | -1.77 |
| 2016 | 0.04 | 0.64 | 0.08 | 0.64 | 0.08 | 0.69 | 0.26 |
| 2017 | 0.37 | -1.20 | -1.84 | -1.20 | -1.84 | -1.55 | -2.05 |
| 2018 | 0.17 | -1.19 | -1.73 | -1.19 | -1.73 | -1.31 | -1.73 |
| 2019 | 1.02 | 0.11 | -0.45 | 0.11 | -0.45 | 0.26 | -0.18 |
| 2020 | 0.36 | -1.23 | -1.56 | -1.23 | -1.56 | -1.27 | -1.52 |
| 2021 | 0.54 | 0.02 | -0.37 | 0.02 | -0.37 | -0.05 | -0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.27

- Top 1% of name-days: 197% of the gross P&L (20% of the absolute contributions); top 10 names: 178%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.54% against -0.44%).
- Against the market: long side -0.06% a year (Sharpe -0.05), short side -0.36% (Sharpe -0.16; positive = its names lagged the market); long share 15%. Raw: long 7.80%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | 0.12% | 0.19 | 0.24 |
| mid | 104% | -0.45% | -0.49 | 0.32 |
| high | 25% | -0.11% | -0.10 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MPWR@2004-11-19 | MPWR | -0.142% | 32.3% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.107% | 24.4% | 2517 |
| ABG@2004-01-02 | ABG | -0.079% | 17.9% | 2517 |
| FIVN@2014-04-04 | FIVN | -0.077% | 17.5% | 1300 |
| LPSN@2004-01-02 | LPSN | -0.068% | 15.5% | 2517 |
| FMI@2013-09-25 |  | -0.064% | 14.6% | 862 |
| AMBA@2012-10-10 | AMBA | -0.063% | 14.3% | 2078 |
| SNAP@2017-03-02 | SNAP | -0.062% | 14.2% | 967 |
| LGIH@2013-11-07 | LGIH | -0.062% | 14.0% | 1574 |
| TWLO@2016-06-23 | TWLO | -0.059% | 13.4% | 1133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00311 | -61.9% | 0.1928% | -4.4% |  |
| 2019-08-08 | GTT@2013-06-17 | GTT | -0.00346 | -46.3% | 0.1602% | -3.7% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00297 | -52.5% | 0.1560% | -3.6% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.00298 | 52.1% | -0.1551% | 3.5% |  |
| 2012-07-19 | MLNX@2007-02-08 | MLNX | -0.00370 | 41.5% | -0.1532% | 3.5% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | -0.00359 | -42.2% | 0.1514% | -3.5% |  |
| 2021-05-04 | CCXI@2012-02-08 | CCXI | -0.00325 | -45.5% | 0.1479% | -3.4% |  |
| 2020-05-06 | LPSN@2004-01-02 | LPSN | -0.00364 | 40.3% | -0.1469% | 3.4% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | -0.00342 | -42.5% | 0.1451% | -3.3% |  |
| 2020-11-09 | DENN@2005-05-10 | DENN | -0.00394 | 36.6% | -0.1439% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.30 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **88,013**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
