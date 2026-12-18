# r2_ma26_aday_beta_spread__lvl_ctrl

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: control (level): the A-day beta beta_A alone, shrunk with its own standard error, on the main's eves.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 13% / -61% |
| rank IC (1 session ahead), mean | 0.0060 |
| IC information ratio, annualised | 2.03 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.80 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.07% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.58 |
| residual Sharpe after momentum and reversal | 0.35 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.59 |
| rank IC x 100 | 0.60 | 1.26 |
| IC t-stat | 2.25 | 1.83 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.91 |
| Sharpe, gross, best-net half-life | 0.18 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | 0.25 |
| best-net half-life | 40 | 10 |
| style R² | 0.19 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.33 | **0.35** | -0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.33 | 0.35 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.12 | -0.22 | 0.01 | 0.00 | -0.22 | -0.08 | 0.00 | -0.08 | 0.10 | 0.01 | 0.21 | 0.19 | 0.20 | -0.13 | 0.19 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.80 | 0.33 | -2.79% | 2.98% | 23.6% |
| 2 | -1.44 | 0.13 | -2.13% | 2.19% | 17.4% |
| 5 | -0.36 | 0.33 | -0.66% | 1.03% | 8.1% |
| 10 | -0.14 | 0.17 | -0.24% | 0.29% | 2.3% |
| 20 | -0.15 | 0.16 | -0.25% | 0.27% | 2.2% |
| 40 | -0.13 | 0.18 | -0.22% | 0.27% | 2.1% |
| 60 | -0.15 | 0.16 | -0.24% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.60 | 0.22 | 0.09 | -0.14 | -0.19 | 0.37 | -0.23 | 0.69 | 0.21 | 0.08 | 0.01 | 0.19 | 1.12 | 0.12 | 0.10 | -0.07 | 0.10 | 0.22 | 0.01 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.80 | -4.55 | 0.80 | -4.55 | 1.72 | 1.33 |
| 2013 | 0.69 | -0.73 | -5.22 | -0.73 | -5.22 | -0.12 | -0.52 |
| 2014 | 0.30 | -0.64 | -4.50 | -0.64 | -4.50 | -1.30 | -1.65 |
| 2015 | 0.75 | 0.78 | -5.31 | 0.78 | -5.31 | -1.76 | -2.08 |
| 2016 | 0.33 | -0.67 | -4.00 | -0.67 | -4.00 | 0.66 | 0.32 |
| 2017 | 2.06 | 1.89 | -4.49 | 1.89 | -4.49 | -0.41 | -0.80 |
| 2018 | 0.23 | 0.90 | -5.12 | 0.90 | -5.12 | 0.57 | 0.19 |
| 2019 | 0.17 | -0.33 | -4.86 | -0.33 | -4.86 | 0.71 | 0.38 |
| 2020 | 1.44 | 1.66 | -1.76 | 1.66 | -1.76 | 0.38 | 0.09 |
| 2021 | -0.40 | 0.30 | -2.42 | 0.30 | -2.42 | 0.81 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.33

- Top 1% of name-days: -93% of the gross P&L (13% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.23% against 0.22%).
- Against the market: long side 0.13% a year (Sharpe 0.38), short side 0.09% (Sharpe 0.22; positive = its names lagged the market); long share 61%. Raw: long 2.22%, short -2.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.20% | 0.60 | 0.04 |
| mid | -18% | -0.04% | -0.12 | 0.04 |
| high | 28% | 0.06% | 0.20 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | -0.018% | -8.1% | 45 |
| GME@2004-01-02 | GME | -0.017% | -7.5% | 284 |
| TRGP@2010-12-07 | TRGP | -0.014% | -6.3% | 284 |
| VHC@2007-12-26 | VHC | -0.013% | -6.0% | 106 |
| ARWR@2004-09-03 | ARWR | -0.013% | -5.9% | 177 |
| STRP@2013-08-01 | STRP | -0.013% | -5.7% | 68 |
| IRBT@2005-11-09 | IRBT | -0.012% | -5.5% | 310 |
| IMPV@2011-11-09 |  | -0.012% | -5.3% | 165 |
| EXAS@2004-01-02 | EXAS | -0.012% | -5.2% | 310 |
| BLUE@2013-06-19 | BLUE | -0.011% | -5.2% | 201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00153 | 50.9% | -0.0778% | -3.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00055 | 134.8% | -0.0739% | -3.4% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | -0.00127 | 56.9% | -0.0722% | -3.3% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00093 | -75.5% | -0.0705% | -3.2% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00163 | -42.8% | 0.0698% | 3.2% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.00156 | 43.3% | -0.0677% | -3.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.00090 | 72.5% | 0.0653% | 3.0% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00122 | 53.0% | 0.0644% | 2.9% |  |
| 2021-12-10 | EVBG@2016-09-16 | EVBG | -0.00139 | -45.4% | 0.0633% | 2.9% |  |
| 2016-11-02 | DYN@2012-10-03 | DYN | -0.00189 | -31.5% | 0.0597% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.46 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **63,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
