# r2_fl34_nt_late_filing_drift__bin42

FL34 late-filing drift, plain: -1 for a firm with an NT 10-K / NT 10-Q notice (known by 15:30, member on the known day) known on rows t-41 .. t (held 42 sessions); others 0, sessions with none NaN.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.56 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.58 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -65% / 44% / -44% |
| rank IC (1 session ahead), mean | -0.0054 |
| IC information ratio, annualised | -0.81 |
| IC t-stat (Newey-West, 10 lags) | -2.46 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0096 / -1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.90% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / 2.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.62 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.29 | 0.33 |
| residual Sharpe after momentum and reversal | 0.56 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.63 |
| rank IC x 100 | -0.54 | 0.26 |
| IC t-stat | -2.46 | 1.62 |
| P&L t-stat, gross, unsmoothed | 0.93 | 1.02 |
| Sharpe, gross, best-net half-life | 0.63 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.50 |
| best-net half-life | 40 | 20 |
| style R² | 0.05 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.63 | **0.56** | 0.17 | 0.01 | 0.04 |
| unsmoothed (h0) | 0.29 | 0.28 | 0.10 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.03 | 0.04 | -0.00 | -0.07 | 0.17 | 0.00 | 0.05 | 0.08 | -0.10 | -0.09 | -0.07 | -0.08 | 0.03 | 0.05 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.29 | 0.01% | 1.51% | 12.0% |
| 2 | 0.01 | 0.25 | 0.07% | 1.09% | 8.6% |
| 5 | 0.18 | 0.38 | 0.94% | 0.79% | 6.2% |
| 10 | 0.39 | 0.57 | 1.92% | 0.61% | 4.8% |
| 20 | 0.46 | 0.62 | 2.10% | 0.50% | 3.9% |
| 40 | 0.47 | 0.63 | 1.90% | 0.42% | 3.3% |
| 60 | 0.46 | 0.63 | 1.72% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.54 | -0.55 | -0.53 | -0.54 | -0.55 | -0.53 | -0.53 | -0.49 | -0.65 | -0.74 | -0.68 | -0.60 | -0.54 | -0.48 | -0.45 | -0.28 | -0.28 | -0.36 | -0.26 | -0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.14 | -0.95 | -1.13 | -0.04 | -0.31 | -0.95 | -1.13 |
| 2013 | -0.34 | 0.81 | 0.61 | 1.43 | 1.13 | 0.81 | 0.61 |
| 2014 | -1.70 | 1.95 | 1.71 | -0.83 | -1.14 | 1.95 | 1.71 |
| 2015 | -0.34 | 0.57 | 0.41 | -0.63 | -0.92 | 0.57 | 0.41 |
| 2016 | 0.60 | -0.47 | -0.66 | -0.52 | -0.91 | -0.47 | -0.66 |
| 2017 | -0.63 | 1.76 | 1.58 | 0.31 | -0.00 | 1.76 | 1.58 |
| 2018 | 0.90 | 2.73 | 2.57 | 0.76 | 0.50 | 2.73 | 2.57 |
| 2019 | -0.37 | 0.03 | -0.14 | 0.35 | 0.03 | 0.03 | -0.14 |
| 2020 | -0.57 | 1.20 | 1.07 | 1.41 | 1.12 | 1.20 | 1.07 |
| 2021 | -1.84 | -0.55 | -0.69 | 0.27 | 0.03 | -0.55 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.63

- Top 1% of name-days: -65% of the gross P&L (44% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.24% against 2.57%).
- Against the market: long side -0.16% a year (Sharpe -0.09), short side 2.70% (Sharpe 0.62; positive = its names lagged the market); long share -6%. Raw: long 7.70%, short -5.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 2.23% | 0.73 | 0.44 |
| mid | -15% | -0.38% | -0.16 | 0.32 |
| high | 28% | 0.72% | 0.35 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.411% | -16.0% | 2517 |
| GVA@2004-01-02 | GVA | -0.387% | -15.1% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.382% | 14.9% | 525 |
| NVAX@2004-01-02 | NVAX | -0.289% | -11.2% | 985 |
| BE@2018-07-25 | BE | -0.269% | -10.5% | 547 |
| APYw@2018-04-27 |  | 0.234% | 9.1% | 295 |
| CRS@2004-01-02 | CRS | -0.228% | -8.9% | 2517 |
| TWGP@2004-10-21 | TWGP | 0.226% | 8.8% | 462 |
| TERP@2014-07-18 |  | -0.205% | -8.0% | 1281 |
| CWEI@2004-01-02 |  | -0.187% | -7.3% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.03422 | 64.9% | -2.2198% | -8.6% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.03301 | -49.9% | 1.6482% | 6.4% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.03572 | -41.8% | 1.4918% | 5.8% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.03854 | -36.9% | 1.4224% | 5.5% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.04276 | 30.5% | -1.3054% | -5.1% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.02872 | 45.2% | -1.2986% | -5.1% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.03221 | 39.7% | -1.2799% | -5.0% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.03378 | -33.5% | 1.1320% | 4.4% |  |
| 2019-03-25 | AVYA@2018-01-17 | AVYA | -0.03257 | 32.6% | -1.0601% | -4.1% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.01693 | -62.3% | 1.0553% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: -97% of the gross P&L (52% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.68% against 1.77%).
- Against the market: long side 0.37% a year (Sharpe 0.16), short side 1.36% (Sharpe 0.22; positive = its names lagged the market); long share 22%. Raw: long 6.62%, short -4.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.66% | 0.36 | 0.41 |
| mid | -16% | -0.27% | -0.07 | 0.31 |
| high | 22% | 0.38% | 0.14 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PUMP@2017-03-17 | PUMP | 0.599% | 33.9% | 484 |
| GY@2004-01-02 | AJRD | -0.566% | -32.1% | 2245 |
| FLR@2004-01-02 | FLR | -0.562% | -31.8% | 2436 |
| FN@2010-06-25 | FN | -0.531% | -30.1% | 2436 |
| AZPN@2004-01-02 | AZPN | 0.408% | 23.1% | 2436 |
| PPC@2009-12-29 | PPC | -0.405% | -22.9% | 2419 |
| QNST@2010-02-11 | QNST | 0.393% | 22.3% | 1242 |
| VREX@2017-01-30 | VREX | 0.387% | 21.9% | 753 |
| MDP@2004-01-02 |  | -0.342% | -19.4% | 2436 |
| GVA@2004-01-02 | GVA | -0.338% | -19.2% | 2436 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.11429 | -36.9% | 4.2181% | 23.9% |  |
| 2017-11-08 | PPC@2009-12-29 | PPC | -0.40720 | 8.8% | -3.5694% | -20.2% |  |
| 2021-02-25 | PLAB@2004-01-02 | PLAB | -0.31944 | -9.6% | 3.0798% | 17.5% |  |
| 2019-05-21 | CIR@2004-01-02 | CIR | -0.07597 | 40.2% | -3.0578% | -17.3% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.07837 | 37.6% | -2.9497% | -16.7% |  |
| 2018-10-24 | MDP@2004-01-02 | MDP | -0.43635 | -5.5% | 2.4088% | 13.7% |  |
| 2020-02-27 | PUMP@2017-03-17 | PUMP | -0.19828 | -11.7% | 2.3190% | 13.1% |  |
| 2014-10-17 | FN@2010-06-25 | FN | -0.26541 | 8.5% | -2.2520% | -12.8% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.04596 | 45.2% | -2.0781% | -11.8% |  |
| 2013-02-11 | DMND@2005-07-21 | DMND | -0.13254 | 15.2% | -2.0143% | -11.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.32 | -0.41 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **40,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
