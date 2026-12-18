# r2_nw8_soft_news_reversal__large

As main in the large half (market-cap rank <= 1,000).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.24 / -0.49 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.11 / -0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -141% / 25% / 136% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.29 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0054 / -1.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.12 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -1.39% |
| daily turnover | 7.0% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / -0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 59% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | 0.05 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.33 | -0.26 |
| residual Sharpe after momentum and reversal | -0.24 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | 0.04 |
| rank IC x 100 | -0.07 | 0.01 |
| IC t-stat | -1.29 | 0.18 |
| P&L t-stat, gross, unsmoothed | -1.12 | -0.88 |
| Sharpe, gross, best-net half-life | -0.08 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.19 |
| best-net half-life | 20 | 60 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.08 | **-0.24** | -0.06 | 0.20 | 0.06 |
| unsmoothed (h0) | -0.33 | -0.49 | 0.07 | 0.33 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.11 | 0.04 | -0.02 | -0.02 | 0.10 | -0.09 | -0.20 | -0.03 | -0.08 | 0.03 | 0.11 | 0.09 | 0.08 | 0.00 | 0.07 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.39 | -0.33 | -9.71% | 7.29% | 57.8% |
| 2 | -0.85 | -0.22 | -5.16% | 3.66% | 29.0% |
| 5 | -0.90 | -0.35 | -3.95% | 2.22% | 17.6% |
| 10 | -0.69 | -0.25 | -2.50% | 1.36% | 10.8% |
| 20 | -0.43 | -0.08 | -1.39% | 0.88% | 7.0% |
| 40 | -0.53 | -0.21 | -1.43% | 0.61% | 4.8% |
| 60 | -0.57 | -0.26 | -1.39% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.01 | 0.01 | 0.01 | 0.06 | 0.08 | 0.04 | -0.00 | -0.01 | 0.07 | -0.02 | 0.07 | 0.00 | -0.04 | -0.03 | -0.06 | 0.01 | -0.02 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.35 | 0.06 | 0.15 | -0.96 | 0.35 | 0.06 |
| 2013 | 0.20 | 0.39 | -0.09 | 1.22 | -0.18 | 0.39 | -0.09 |
| 2014 | -0.09 | -0.16 | -0.90 | -1.48 | -3.46 | -0.16 | -0.90 |
| 2015 | -0.11 | -0.14 | -0.59 | -1.15 | -2.35 | -0.14 | -0.59 |
| 2016 | 0.27 | -0.64 | -0.98 | 0.93 | -0.00 | -0.64 | -0.98 |
| 2017 | -0.19 | 0.56 | 0.18 | -0.50 | -2.34 | 0.56 | 0.18 |
| 2018 | -0.40 | -1.22 | -1.57 | -2.25 | -3.36 | -1.22 | -1.57 |
| 2019 | -0.09 | -0.68 | -0.96 | -0.02 | -0.45 | -0.68 | -0.96 |
| 2020 | -0.10 | -0.21 | -0.48 | -0.31 | -1.10 | -0.21 | -0.48 |
| 2021 | -0.07 | 0.66 | 0.25 | -0.48 | -1.76 | 0.66 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.08

- Top 1% of name-days: -141% of the gross P&L (25% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.35% against -0.26%).
- Against the market: long side -0.21% a year (Sharpe -0.06), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 95%. Raw: long 7.65%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | -0.16% | -0.19 | 0.03 |
| mid | -230% | 0.60% | 0.41 | 0.18 |
| high | 267% | -0.70% | -0.23 | 0.77 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MWD@2004-01-02 | MS | -0.281% | 107.1% | 2361 |
| EROS@2013-11-13 | EROS | -0.221% | 84.4% | 815 |
| DB@2004-01-02 | DB | 0.211% | -80.4% | 2275 |
| RIMM@2004-01-02 | BB | 0.189% | -71.9% | 2049 |
| FB@2012-05-18 | FB | 0.184% | -70.2% | 2069 |
| PLUG@2004-01-02 | PLUG | -0.173% | 66.0% | 400 |
| ARRY@2004-01-02 |  | 0.155% | -59.3% | 52 |
| APHA@2018-11-02 |  | -0.148% | 56.4% | 101 |
| ZM@2019-04-18 | ZM | -0.140% | 53.5% | 439 |
| MRNA@2018-12-07 | MRNA | -0.131% | 50.0% | 496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-11 | QSC@2004-01-02 | QCOR | -0.10155 | -14.9% | 1.5157% | -57.9% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.02739 | 47.2% | 1.2915% | -49.3% |  |
| 2012-11-29 | KSS@2004-01-02 | KSS | 0.10204 | -12.0% | -1.2229% | 46.7% |  |
| 2019-05-21 | ARRY@2004-01-02 | ARRY | 0.04547 | 22.9% | 1.0434% | -39.8% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02816 | 36.0% | -1.0147% | 38.7% |  |
| 2012-11-08 | KSS@2004-01-02 | KSS | 0.19777 | -5.1% | -1.0085% | 38.5% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.04883 | -20.0% | -0.9766% | 37.3% |  |
| 2016-09-30 | DB@2004-01-02 | DB | 0.05479 | 14.0% | 0.7684% | -29.3% |  |
| 2020-07-06 | PLUG@2004-01-02 | PLUG | -0.07819 | 9.7% | -0.7561% | 28.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00763 | 97.6% | -0.7447% | 28.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 49% of the gross P&L (15% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe -0.49 (return a year -3.03% against -2.27%).
- Against the market: long side -1.17% a year (Sharpe -0.19), short side -1.08% (Sharpe -0.21; positive = its names lagged the market); long share 52%. Raw: long 2.56%, short -4.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.21% | -0.14 | 0.01 |
| mid | -12% | 0.27% | 0.07 | 0.09 |
| high | 102% | -2.33% | -0.42 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TCB@2004-01-02 |  | 0.824% | -36.3% | 8 |
| BA@2004-01-02 | BA | -0.556% | 24.5% | 388 |
| SODA@2010-11-03 | SODA | 0.423% | -18.6% | 69 |
| BIIB@2004-01-02 | BIIB | -0.420% | 18.5% | 150 |
| MRNA@2018-12-07 | MRNA | -0.407% | 17.9% | 110 |
| ERTS@2004-01-02 | EA | -0.381% | 16.8% | 150 |
| BLUE@2013-06-19 | BLUE | -0.377% | 16.6% | 51 |
| GMCR@2004-01-02 | GMCR | 0.375% | -16.5% | 43 |
| F@2004-01-02 | F | 0.359% | -15.8% | 437 |
| RIMM@2004-01-02 | BB | -0.322% | 14.2% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.09263 | 92.6% | 8.5782% | -37.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.05364 | 71.9% | 3.8585% | -17.0% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.05528 | -48.7% | -2.6922% | 11.9% |  |
| 2020-11-06 | GBT@2015-08-12 | GBT | -0.07223 | -36.7% | 2.6476% | -11.7% |  |
| 2020-11-09 | BIIB@2004-01-02 | BIIB | 0.08735 | -28.2% | -2.4602% | 10.8% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.04469 | 44.0% | -1.9650% | 8.7% |  |
| 2018-06-07 | NKTR@2004-01-02 | NKTR | 0.16749 | -11.7% | -1.9574% | 8.6% |  |
| 2016-09-30 | DB@2004-01-02 | DB | 0.13869 | 14.0% | 1.9450% | -8.6% |  |
| 2012-05-03 | SODA@2010-11-03 | SODA | -0.19374 | -9.8% | 1.8907% | -8.3% |  |
| 2021-02-10 | MSTR@2004-01-02 | MSTR | -0.08012 | -23.4% | 1.8785% | -8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | -0.02 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **64,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
