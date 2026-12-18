# r2_xs11_uncovered_filing__x502_hold15

As __x502_hold21, held flat 15 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.61 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.57 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 46% / 29% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 10.0% |
| cost-model cost a year | 4.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 1.34% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.45 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.43 | 0.31 |
| residual Sharpe after momentum and reversal | 0.61 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.51 |
| rank IC x 100 | -0.02 | -0.02 |
| IC t-stat | -0.39 | -0.36 |
| P&L t-stat, gross, unsmoothed | 1.27 | 0.92 |
| Sharpe, gross, best-net half-life | 0.40 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.01 |
| best-net half-life | 10 | 20 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.48 | **0.61** | 0.01 | -0.17 | 0.02 |
| unsmoothed (h0) | 0.43 | 0.55 | -0.02 | -0.18 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | 0.00 | 0.09 | -0.05 | -0.10 | 0.06 | 0.14 | 0.02 | 0.09 | -0.03 | -0.05 | -0.06 | -0.06 | -0.01 | 0.05 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.43 | -2.12% | 3.94% | 31.3% |
| 2 | -0.16 | 0.48 | -0.66% | 2.45% | 19.4% |
| 5 | -0.11 | 0.46 | -0.40% | 1.78% | 14.1% |
| 10 | -0.11 | 0.40 | -0.32% | 1.26% | 10.0% |
| 20 | -0.14 | 0.30 | -0.36% | 0.85% | 6.7% |
| 40 | -0.22 | 0.18 | -0.46% | 0.59% | 4.7% |
| 60 | -0.24 | 0.15 | -0.46% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.04 | 0.06 | 0.05 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.06 | 0.06 | 0.06 | 0.09 | 0.05 | 0.07 | 0.06 | 0.02 | 0.05 | 0.05 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.70 | 0.95 | 2.17 | 1.12 | 1.11 | 0.50 |
| 2013 | -0.04 | 0.54 | -0.29 | -0.50 | -1.63 | 1.93 | 1.25 |
| 2014 | -0.26 | -0.58 | -1.37 | -0.61 | -1.65 | -0.06 | -0.73 |
| 2015 | 0.11 | 1.78 | 1.11 | 1.99 | 1.01 | 1.44 | 0.94 |
| 2016 | 0.13 | 1.68 | 0.98 | 2.09 | 1.15 | 1.00 | 0.46 |
| 2017 | -0.10 | -1.24 | -1.91 | -1.76 | -2.54 | -0.42 | -0.99 |
| 2018 | 0.08 | 0.06 | -0.50 | 0.49 | -0.27 | -0.01 | -0.54 |
| 2019 | 0.12 | 1.45 | 0.76 | 0.76 | -0.14 | 0.99 | 0.44 |
| 2020 | -0.04 | 1.46 | 1.01 | 1.77 | 1.13 | 0.74 | 0.43 |
| 2021 | -0.25 | -2.13 | -2.74 | -2.12 | -2.92 | -2.28 | -2.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.48

- Top 1% of name-days: 73% of the gross P&L (46% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.32% against 2.04%).
- Against the market: long side 0.10% a year (Sharpe 0.03), short side 1.90% (Sharpe 0.57; positive = its names lagged the market); long share 5%. Raw: long 7.90%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.99% | 0.33 | 0.33 |
| mid | 66% | 1.34% | 0.47 | 0.36 |
| high | -14% | -0.29% | -0.14 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOSL@2004-01-02 | FOSL | -0.268% | -13.1% | 1210 |
| LXU@2004-01-02 | LXU | 0.195% | 9.6% | 1592 |
| ANAC@2010-11-24 |  | 0.185% | 9.0% | 568 |
| MPET@2004-01-02 | TELL | 0.165% | 8.1% | 423 |
| NVAX@2004-01-02 | NVAX | 0.163% | 8.0% | 527 |
| IVC@2004-01-02 | IVC | -0.160% | -7.8% | 1509 |
| HAL@2004-01-02 | HAL | 0.159% | 7.8% | 1228 |
| VNTR@2017-08-03 | VNTR | 0.152% | 7.4% | 27 |
| VVI@2004-01-02 | VVI | -0.150% | -7.3% | 1815 |
| AT@2010-07-23 | AT | 0.146% | 7.2% | 311 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.03193 | 87.7% | -2.8010% | -13.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.03000 | 55.7% | 1.6703% | 8.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00792 | 172.2% | -1.3640% | -6.7% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.02228 | -53.5% | -1.1924% | -5.8% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.02846 | -35.2% | -1.0012% | -4.9% |  |
| 2013-02-20 | HNR@2004-01-02 | HNR | -0.02356 | -40.5% | 0.9543% | 4.7% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.01991 | 47.6% | -0.9477% | -4.6% |  |
| 2019-01-30 | ALDR@2014-05-08 | ALDR | -0.05420 | 17.5% | -0.9470% | -4.6% |  |
| 2021-01-26 | CTL@2004-01-02 | LUMN | 0.03192 | 28.1% | 0.8967% | 4.4% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | -0.01879 | -44.0% | 0.8272% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 97% of the gross P&L (14% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 2.45% against 2.07%).
- Against the market: long side -0.08% a year (Sharpe -0.02), short side 2.08% (Sharpe 0.55; positive = its names lagged the market); long share -4%. Raw: long 7.72%, short -5.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.70% | 0.20 | 0.33 |
| mid | 59% | 1.21% | 0.38 | 0.36 |
| high | 7% | 0.15% | 0.07 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FOSL@2004-01-02 | FOSL | -0.274% | -13.3% | 75 |
| ZGNX@2010-11-23 | ZGNX | -0.231% | -11.2% | 140 |
| LXU@2004-01-02 | LXU | 0.222% | 10.7% | 402 |
| VVI@2004-01-02 | VVI | -0.200% | -9.7% | 165 |
| MPET@2004-01-02 | TELL | 0.195% | 9.4% | 64 |
| RNT@2004-01-02 | PRG | 0.194% | 9.4% | 236 |
| SWN@2004-01-02 | SWN | 0.184% | 8.9% | 161 |
| ANAC@2010-11-24 |  | 0.182% | 8.8% | 82 |
| CDIS@2004-01-02 | HLX | 0.177% | 8.6% | 296 |
| FNB@2004-01-02 | FNB | 0.170% | 8.2% | 180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01729 | 172.2% | -2.9774% | -14.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.03019 | 87.7% | -2.6485% | -12.8% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.03238 | 55.7% | 1.8026% | 8.7% |  |
| 2019-01-30 | ALDR@2014-05-08 | ALDR | -0.06555 | 17.5% | -1.1452% | -5.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01777 | -62.3% | -1.1069% | -5.4% |  |
| 2021-01-26 | CTL@2004-01-02 | LUMN | 0.03792 | 28.1% | 1.0653% | 5.2% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.02859 | -35.2% | -1.0057% | -4.9% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | -0.02751 | 36.0% | -0.9889% | -4.8% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.01905 | 51.8% | 0.9858% | 4.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01210 | -81.2% | -0.9823% | -4.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.02 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **18,398**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
