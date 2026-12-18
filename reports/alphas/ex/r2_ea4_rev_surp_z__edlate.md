# r2_ea4_rev_surp_z__edlate

EA4 DIAGNOSTIC (decision 2, not tradable): main score on records last edited more than two years after the release.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.67 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.78 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 30% / 19% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.06 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0064 / 3.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.14% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 1.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.89 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.62 | 0.70 |
| residual Sharpe after momentum and reversal | 0.67 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.98 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 3.06 | 3.43 |
| P&L t-stat, gross, unsmoothed | 2.02 | 2.14 |
| Sharpe, gross, best-net half-life | 0.54 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.71 | **0.67** | 0.26 | -0.05 | 0.11 |
| unsmoothed (h0) | 0.62 | 0.57 | 0.25 | -0.05 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.07 | 0.06 | 0.10 | -0.08 | 0.07 | 0.43 | 0.02 | 0.31 | 0.11 | -0.26 | -0.23 | -0.18 | -0.18 | 0.29 | 0.28 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.62 | 0.01% | 2.18% | 17.3% |
| 2 | 0.26 | 0.71 | 0.92% | 1.33% | 10.5% |
| 5 | 0.23 | 0.58 | 0.75% | 0.88% | 7.0% |
| 10 | 0.26 | 0.54 | 0.83% | 0.64% | 5.1% |
| 20 | 0.28 | 0.51 | 0.89% | 0.51% | 4.0% |
| 40 | 0.31 | 0.51 | 1.02% | 0.42% | 3.4% |
| 60 | 0.35 | 0.54 | 1.14% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.15 | 0.13 | 0.13 | 0.16 | 0.16 | 0.18 | 0.16 | 0.19 | 0.19 | 0.19 | 0.19 | 0.16 | 0.16 | 0.15 | 0.16 | 0.12 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.60 | -0.99 | -0.21 | -0.75 | -0.56 | -0.78 |
| 2013 | 0.20 | 1.79 | 0.54 | 2.15 | 0.67 | 1.44 | 0.89 |
| 2014 | 0.08 | 1.70 | 0.51 | 2.15 | 0.60 | 0.99 | 0.54 |
| 2015 | 0.44 | 1.58 | 1.03 | 1.08 | 0.36 | 2.14 | 1.92 |
| 2016 | 0.05 | -0.52 | -1.10 | -0.17 | -0.94 | -1.05 | -1.27 |
| 2017 | 0.23 | 0.13 | -0.35 | 0.10 | -0.60 | 0.54 | 0.34 |
| 2018 | 0.06 | -0.54 | -1.07 | -0.71 | -1.46 | 1.53 | 1.33 |
| 2019 | 0.07 | 1.66 | 1.21 | 1.28 | 0.69 | 0.09 | -0.09 |
| 2020 | 0.11 | 0.82 | 0.48 | 0.58 | 0.10 | 0.91 | 0.77 |
| 2021 | 0.29 | 1.69 | 1.39 | 1.52 | 1.08 | 0.40 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.71

- Top 1% of name-days: 23% of the gross P&L (30% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.66% against 2.48%).
- Against the market: long side 0.90% a year (Sharpe 0.30), short side 1.58% (Sharpe 0.55; positive = its names lagged the market); long share 36%. Raw: long 8.62%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.88% | 0.38 | 0.28 |
| mid | 17% | 0.41% | 0.20 | 0.28 |
| high | 48% | 1.19% | 0.59 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | 0.438% | 17.6% | 229 |
| SGH@2017-05-24 | SGH | -0.316% | -12.7% | 877 |
| SQ@2015-11-19 | SQ | 0.265% | 10.7% | 1229 |
| GEB@2004-01-02 | INO | -0.249% | -10.0% | 1246 |
| TSE@2014-06-12 | TSE | -0.246% | -9.9% | 1431 |
| CELH@2017-05-24 | CELH | 0.244% | 9.8% | 234 |
| SHOP@2015-05-21 | SHOP | 0.198% | 8.0% | 1325 |
| MSTR@2004-01-02 | MSTR | -0.190% | -7.7% | 2348 |
| FNV@2011-09-08 | FNV | 0.168% | 6.7% | 570 |
| RAD@2004-01-02 | RAD | 0.162% | 6.5% | 1185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00929 | 168.1% | -1.5610% | -6.3% |  |
| 2020-10-22 | UCBI@2004-01-02 | UCBI | -0.14222 | 8.6% | -1.2163% | -4.9% |  |
| 2021-04-29 | CARA@2014-01-31 | CARA | 0.02592 | -45.4% | -1.1778% | -4.7% |  |
| 2021-01-19 | DTIL@2019-03-28 | DTIL | 0.03188 | 29.6% | 0.9422% | 3.8% |  |
| 2021-10-18 | FCEL@2004-01-02 | FCEL | 0.04956 | 18.3% | 0.9053% | 3.6% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01167 | -75.9% | 0.8857% | 3.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.01001 | 71.6% | -0.7163% | -2.9% |  |
| 2021-07-22 | TRNE@2019-05-03 | DM | 0.11101 | -6.2% | -0.6851% | -2.8% |  |
| 2017-10-13 | LCI@2004-01-02 | LCI | -0.05898 | 11.2% | -0.6631% | -2.7% |  |
| 2020-09-29 | MYOV@2016-10-27 | MYOV | 0.02566 | -25.8% | -0.6620% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 20% of the gross P&L (22% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 2.62% against 2.42%).
- Against the market: long side 1.20% a year (Sharpe 0.36), short side 1.22% (Sharpe 0.38; positive = its names lagged the market); long share 49%. Raw: long 8.66%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.46% | 0.18 | 0.27 |
| mid | 26% | 0.64% | 0.27 | 0.28 |
| high | 54% | 1.32% | 0.58 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FCEL@2004-01-02 | FCEL | 0.302% | 12.5% | 145 |
| SGH@2017-05-24 | SGH | -0.287% | -11.8% | 546 |
| SQ@2015-11-19 | SQ | 0.267% | 11.0% | 816 |
| PANW@2012-07-20 | PANW | 0.253% | 10.4% | 1352 |
| CELH@2017-05-24 | CELH | 0.247% | 10.2% | 182 |
| ANGI@2011-11-17 | ANGI | -0.236% | -9.7% | 1337 |
| PLUS@2004-01-02 | PLUS | -0.227% | -9.4% | 656 |
| TSE@2014-06-12 | TSE | -0.215% | -8.9% | 1003 |
| LCI@2004-01-02 | LCI | -0.201% | -8.3% | 1076 |
| GEB@2004-01-02 | INO | -0.192% | -7.9% | 872 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-08 | ANGI@2011-11-17 | ANGI | 0.12826 | -13.3% | -1.7115% | -7.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00990 | 168.1% | -1.6645% | -6.9% |  |
| 2020-07-13 | AAVL@2014-07-31 | ADVM | -0.15912 | -8.0% | 1.2806% | 5.3% |  |
| 2017-10-13 | LCI@2004-01-02 | LCI | -0.11298 | 11.2% | -1.2704% | -5.3% |  |
| 2020-10-22 | UCBI@2004-01-02 | UCBI | -0.14222 | 8.6% | -1.2163% | -5.0% |  |
| 2020-07-15 | DTIL@2019-03-28 | DTIL | 0.16069 | 6.9% | 1.1050% | 4.6% |  |
| 2020-07-13 | DTIL@2019-03-28 | DTIL | 0.17788 | -5.8% | -1.0237% | -4.2% |  |
| 2020-01-14 | OSTK@2004-01-02 | OSTK | 0.08803 | 10.1% | 0.8913% | 3.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.01172 | -75.9% | 0.8892% | 3.7% |  |
| 2020-07-15 | PLUS@2004-01-02 | PLUS | -0.13847 | 6.4% | -0.8890% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.13 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **30,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
