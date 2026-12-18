# r2_xs19_ea_drift_short_response__flip_rev

As __flip with S from revenue_sue only.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.63 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.84 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 16% / 3% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.62 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 4.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.65% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.22% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.56 |
| best-gross half-life | 20 | 2 |
| Sharpe, gross, unsmoothed | 0.62 | 0.48 |
| residual Sharpe after momentum and reversal | 0.63 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.60 |
| rank IC x 100 | 0.30 | 0.31 |
| IC t-stat | 4.62 | 4.04 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.49 |
| Sharpe, gross, best-net half-life | 0.73 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.75 | **0.63** | 0.47 | 0.05 | 0.51 |
| unsmoothed (h0) | 0.62 | 0.44 | 0.44 | 0.05 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.25 | 0.06 | -0.07 | 0.11 | 0.64 | -0.09 | 0.54 | 0.04 | -0.44 | -0.41 | -0.32 | -0.33 | 0.56 | 0.73 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.62 | -0.98% | 2.85% | 22.6% |
| 2 | 0.07 | 0.69 | 0.24% | 1.80% | 14.2% |
| 5 | 0.21 | 0.68 | 0.67% | 1.19% | 9.5% |
| 10 | 0.39 | 0.73 | 1.17% | 0.76% | 6.1% |
| 20 | 0.50 | 0.75 | 1.49% | 0.52% | 4.1% |
| 40 | 0.53 | 0.74 | 1.62% | 0.39% | 3.1% |
| 60 | 0.53 | 0.73 | 1.65% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.30 | 0.31 | 0.33 | 0.33 | 0.33 | 0.30 | 0.29 | 0.30 | 0.28 | 0.27 | 0.27 | 0.28 | 0.29 | 0.28 | 0.28 | 0.27 | 0.24 | 0.26 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.08 | 0.67 | 0.18 | -1.06 | 0.96 | 0.65 |
| 2013 | -0.01 | -0.92 | -1.45 | -0.82 | -2.29 | -1.23 | -1.63 |
| 2014 | 0.09 | 1.72 | 1.24 | 0.71 | -0.68 | 1.63 | 1.30 |
| 2015 | 0.55 | 1.63 | 1.35 | 1.01 | 0.06 | 1.69 | 1.46 |
| 2016 | 0.14 | -1.55 | -1.81 | -1.81 | -2.81 | -1.52 | -1.72 |
| 2017 | 0.56 | 3.16 | 2.83 | 3.87 | 2.69 | 2.79 | 2.56 |
| 2018 | 0.58 | 2.05 | 1.69 | 2.02 | 0.77 | 2.01 | 1.77 |
| 2019 | 0.32 | -0.03 | -0.32 | 0.30 | -0.71 | 0.00 | -0.22 |
| 2020 | 0.31 | 1.13 | 0.98 | 1.38 | 0.84 | 1.32 | 1.19 |
| 2021 | 0.46 | 0.21 | 0.02 | -0.33 | -1.01 | 0.07 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.75

- Top 1% of name-days: -6% of the gross P&L (16% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.44% against 2.25%).
- Against the market: long side 2.12% a year (Sharpe 0.92), short side 0.12% (Sharpe 0.08; positive = its names lagged the market); long share 95%. Raw: long 9.99%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.45% | 0.42 | 0.29 |
| mid | 71% | 1.59% | 1.07 | 0.34 |
| high | 10% | 0.21% | 0.14 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.201% | -8.9% | 2203 |
| FTNT@2009-11-18 | FTNT | 0.068% | 3.0% | 2371 |
| VEEV@2013-10-16 | VEEV | 0.060% | 2.7% | 1783 |
| SGMS@2004-01-02 | SGMS | -0.059% | -2.6% | 2517 |
| HUBS@2014-10-09 | HUBS | 0.057% | 2.5% | 1546 |
| FIVN@2014-04-04 | FIVN | 0.053% | 2.4% | 1296 |
| PANW@2012-07-20 | PANW | 0.052% | 2.3% | 2035 |
| GOGO@2013-06-21 | GOGO | -0.052% | -2.3% | 1336 |
| SQ@2015-11-19 | SQ | 0.050% | 2.2% | 1171 |
| LULU@2007-07-30 | LULU | 0.049% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00585 | 134.8% | -0.7891% | -3.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00585 | 92.7% | -0.5426% | -2.4% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00576 | 67.9% | -0.3912% | -1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00365 | 98.0% | 0.3581% | 1.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00567 | -60.0% | 0.3400% | 1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00297 | 103.9% | -0.3090% | -1.4% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.00522 | 57.4% | -0.2995% | -1.3% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00579 | 51.1% | -0.2959% | -1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00313 | 85.3% | 0.2670% | 1.2% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00582 | -44.3% | 0.2577% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 27% of the gross P&L (22% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.25% against 2.12%).
- Against the market: long side 1.53% a year (Sharpe 0.51), short side 0.59% (Sharpe 0.26; positive = its names lagged the market); long share 72%. Raw: long 9.40%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.78% | 0.54 | 0.29 |
| mid | 64% | 1.36% | 0.74 | 0.32 |
| high | -1% | -0.03% | -0.01 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.419% | -19.8% | 976 |
| LULU@2007-07-30 | LULU | 0.174% | 8.2% | 1188 |
| ORCL@2004-01-02 | ORCL | -0.118% | -5.5% | 1208 |
| DOMO@2018-06-29 | DOMO | 0.116% | 5.5% | 286 |
| ZS@2018-03-16 | ZS | -0.111% | -5.3% | 318 |
| KMRT@2004-01-02 | SHLD | 0.110% | 5.2% | 694 |
| FDS@2004-01-02 | FDS | 0.100% | 4.7% | 925 |
| JOYG@2004-01-02 |  | 0.099% | 4.7% | 652 |
| BOX@2015-01-23 | BOX | 0.095% | 4.5% | 678 |
| SPWH@2014-04-17 | SPWH | 0.091% | 4.3% | 222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-13 | GME@2004-01-02 | GME | -0.01880 | 57.4% | -1.0789% | -5.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00955 | 92.7% | -0.8852% | -4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00545 | 134.8% | -0.7345% | -3.5% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01466 | 42.6% | 0.6245% | 3.0% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04283 | 14.1% | -0.6021% | -2.8% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01140 | 51.1% | -0.5821% | -2.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02231 | 24.8% | -0.5535% | -2.6% |  |
| 2012-10-08 | PRGS@2004-01-02 | PRGS | -0.03957 | -13.8% | 0.5453% | 2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00545 | 98.0% | 0.5340% | 2.5% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.01814 | 27.1% | -0.4915% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.37 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **35,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
