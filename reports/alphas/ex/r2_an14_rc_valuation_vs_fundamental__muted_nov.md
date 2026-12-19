# r2_an14_rc_valuation_vs_fundamental__muted_nov

Every unconfirmed rating change (a * z1530[k] < 0.66) except V, sign a, DECAY 21: AN1's main without the V cell.

Family AN, catalogue idea AN14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 12% / -3% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 3.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.68% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.83 |
| residual Sharpe after momentum and reversal | 0.72 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.95 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 3.33 | 3.35 |
| P&L t-stat, gross, unsmoothed | 3.20 | 3.10 |
| Sharpe, gross, best-net half-life | 0.83 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.72** | 0.07 | 0.18 | 0.04 |
| unsmoothed (h0) | 0.88 | 0.72 | 0.07 | 0.18 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.18 | 0.09 | 0.04 | 0.02 | 0.03 | 0.20 | -0.22 | 0.06 | -0.09 | -0.16 | -0.01 | -0.06 | 0.01 | 0.07 | 0.15 | 0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.88 | -0.32% | 3.35% | 26.6% |
| 2 | -0.05 | 0.64 | -0.18% | 2.08% | 16.5% |
| 5 | 0.10 | 0.69 | 0.30% | 1.50% | 11.9% |
| 10 | 0.25 | 0.77 | 0.63% | 1.10% | 8.7% |
| 20 | 0.37 | 0.83 | 0.82% | 0.77% | 6.1% |
| 40 | 0.42 | 0.83 | 0.83% | 0.55% | 4.4% |
| 60 | 0.45 | 0.83 | 0.85% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.12 | 0.09 | 0.09 | 0.10 | 0.10 | 0.12 | 0.12 | 0.12 | 0.10 | 0.12 | 0.12 | 0.13 | 0.13 | 0.14 | 0.12 | 0.11 | 0.11 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 0.44 | -0.64 | 0.44 | -0.64 | 0.65 | 0.34 |
| 2013 | 0.27 | 2.54 | 1.24 | 2.54 | 1.24 | 1.31 | 0.77 |
| 2014 | 0.30 | 0.76 | -0.32 | 0.76 | -0.32 | 1.14 | 0.73 |
| 2015 | 0.20 | 1.93 | 0.87 | 1.93 | 0.87 | 1.25 | 0.79 |
| 2016 | -0.05 | -0.19 | -1.20 | -0.19 | -1.20 | -1.11 | -1.55 |
| 2017 | 0.26 | 2.04 | 0.99 | 2.04 | 0.99 | 1.39 | 0.94 |
| 2018 | 0.29 | 1.59 | 0.51 | 1.59 | 0.51 | 0.88 | 0.43 |
| 2019 | -0.02 | -0.12 | -1.21 | -0.12 | -1.21 | 1.46 | 1.04 |
| 2020 | 0.15 | 0.44 | -0.23 | 0.44 | -0.23 | -0.08 | -0.37 |
| 2021 | 0.06 | 0.34 | -0.44 | 0.34 | -0.44 | 2.12 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: 23% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.61% against 3.28%).
- Against the market: long side 1.97% a year (Sharpe 0.62), short side 1.30% (Sharpe 0.41; positive = its names lagged the market); long share 60%. Raw: long 9.86%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.11% | 0.76 | 0.10 |
| mid | 31% | 1.01% | 0.45 | 0.27 |
| high | 35% | 1.16% | 0.40 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.310% | -9.5% | 626 |
| RIMM@2004-01-02 | BB | 0.238% | 7.2% | 520 |
| OIS@2004-01-02 | OIS | -0.168% | -5.1% | 372 |
| PTEN@2004-01-02 | PTEN | 0.162% | 4.9% | 629 |
| PLAY@2014-10-10 | PLAY | -0.146% | -4.4% | 117 |
| VRX@2004-01-02 | BHC | 0.141% | 4.3% | 375 |
| AVII@2004-01-02 | SRPT | -0.141% | -4.3% | 212 |
| TRGP@2010-12-07 | TRGP | 0.139% | 4.3% | 427 |
| SPR@2006-11-21 | SPR | 0.135% | 4.1% | 458 |
| KBH@2004-01-02 | KBH | -0.133% | -4.1% | 580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00535 | 199.7% | -1.0692% | -3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00781 | 130.4% | -1.0183% | -3.1% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02718 | 35.4% | -0.9625% | -2.9% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.02779 | 33.2% | 0.9217% | 2.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.01141 | 76.6% | -0.8741% | -2.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00953 | -87.3% | 0.8323% | 2.5% | yes |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01530 | -53.9% | -0.8244% | -2.5% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.01563 | -46.1% | -0.7214% | -2.2% |  |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.01421 | 48.9% | -0.6956% | -2.1% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.01139 | 57.4% | -0.6538% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.18 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **89,791**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
