# r2_ow67_13d_first_fast__fade

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; -v held K+21 .. K+62 (the later give-back; window 1,230 days).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.61 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -238% / 38% / -101% |
| rank IC (1 session ahead), mean | -0.0044 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.33 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0130 / -2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.93% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 1.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.24 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | -0.00 |
| residual Sharpe after momentum and reversal | 0.52 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.43 |
| rank IC x 100 | -0.44 | -0.02 |
| IC t-stat | -2.33 | -0.15 |
| P&L t-stat, gross, unsmoothed | 0.47 | -0.01 |
| Sharpe, gross, best-net half-life | 0.42 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.52** | 0.08 | -0.15 | 0.03 |
| unsmoothed (h0) | 0.17 | 0.22 | 0.08 | -0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.09 | 0.03 | 0.01 | -0.17 | 0.08 | 0.13 | 0.10 | 0.02 | -0.07 | -0.08 | 0.01 | -0.05 | 0.01 | 0.07 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.17 | -0.65% | 1.34% | 10.6% |
| 2 | 0.01 | 0.23 | 0.06% | 0.94% | 7.5% |
| 5 | 0.05 | 0.24 | 0.26% | 0.80% | 6.3% |
| 10 | 0.07 | 0.26 | 0.36% | 0.70% | 5.5% |
| 20 | 0.12 | 0.30 | 0.54% | 0.59% | 4.7% |
| 40 | 0.21 | 0.39 | 0.85% | 0.49% | 3.9% |
| 60 | 0.24 | 0.42 | 0.93% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.44 | -0.47 | -0.48 | -0.44 | -0.44 | -0.43 | -0.41 | -0.38 | -0.45 | -0.48 | -0.50 | -0.48 | -0.51 | -0.46 | -0.45 | -0.44 | -0.34 | -0.35 | -0.37 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | -0.14 | -0.36 | -0.08 | -0.41 | -0.14 | -0.36 |
| 2013 | -0.84 | 0.10 | -0.10 | 0.66 | 0.27 | 0.10 | -0.10 |
| 2014 | -1.01 | 0.26 | -0.03 | -0.10 | -0.52 | 0.26 | -0.03 |
| 2015 | -0.56 | 2.51 | 2.24 | 0.42 | 0.07 | 2.51 | 2.24 |
| 2016 | 0.16 | -0.90 | -1.10 | -0.78 | -1.07 | -0.90 | -1.10 |
| 2017 | -0.32 | 0.18 | -0.03 | 0.30 | -0.04 | 0.18 | -0.03 |
| 2018 | 0.51 | 0.84 | 0.60 | -0.06 | -0.41 | 0.84 | 0.60 |
| 2019 | -0.65 | 0.81 | 0.60 | -0.24 | -0.55 | 0.81 | 0.60 |
| 2020 | 0.60 | 1.03 | 0.89 | 2.47 | 2.24 | 1.03 | 0.89 |
| 2021 | -1.40 | 0.17 | 0.04 | -0.82 | -0.99 | 0.17 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -238% of the gross P&L (38% of the absolute contributions); top 10 names: -101%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.13% against 1.62%).
- Against the market: long side 0.36% a year (Sharpe 0.21), short side 1.20% (Sharpe 0.28; positive = its names lagged the market); long share 23%. Raw: long 8.22%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.08% | 0.46 | 0.37 |
| mid | 30% | 0.49% | 0.19 | 0.36 |
| high | 3% | 0.06% | 0.03 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.597% | -36.8% | 251 |
| GME@2004-01-02 | GME | -0.464% | -28.6% | 2285 |
| ACAD@2004-05-27 | ACAD | -0.356% | -21.9% | 2245 |
| IPOA@2017-09-29 | SPCE | -0.342% | -21.1% | 545 |
| DFNS@2020-03-23 | IRNT | 0.303% | 18.7% | 42 |
| TRNE@2019-05-03 | DM | 0.261% | 16.1% | 232 |
| CWEI@2004-01-02 |  | -0.222% | -13.7% | 1340 |
| SWAV@2019-03-07 | SWAV | -0.222% | -13.7% | 464 |
| NTN@2004-01-02 | BTX | 0.207% | 12.7% | 127 |
| DNJR@2018-03-20 | BTBT | -0.205% | -12.7% | 190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.01681 | 109.7% | -1.8436% | -11.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.02749 | 64.4% | -1.7695% | -10.9% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.03521 | 42.4% | -1.4931% | -9.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00694 | 168.1% | -1.1660% | -7.2% |  |
| 2021-12-16 | VIH@2020-11-19 | BKKT | -0.03253 | -34.0% | 1.1064% | 6.8% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.03378 | 31.8% | -1.0756% | -6.6% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.01490 | -71.0% | 1.0582% | 6.5% |  |
| 2021-03-01 | MARA@2014-07-28 | MARA | -0.03494 | 27.7% | -0.9677% | -6.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00843 | 114.4% | -0.9645% | -6.0% |  |
| 2013-03-21 | ACAD@2004-05-27 | ACAD | -0.03932 | 23.9% | -0.9401% | -5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: -404% of the gross P&L (51% of the absolute contributions); top 10 names: -127%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.25% against 0.93%).
- Against the market: long side 0.36% a year (Sharpe 0.17), short side 0.57% (Sharpe 0.09; positive = its names lagged the market); long share 39%. Raw: long 8.23%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.47% | 0.12 | 0.34 |
| mid | -15% | -0.14% | -0.03 | 0.36 |
| high | 64% | 0.60% | 0.22 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.533% | -57.1% | 251 |
| DNJR@2018-03-20 | BTBT | -0.420% | -45.0% | 190 |
| LXU@2004-01-02 | LXU | -0.418% | -44.7% | 1592 |
| IPOA@2017-09-29 | SPCE | -0.397% | -42.5% | 545 |
| BCRX@2004-01-02 | BCRX | 0.308% | 33.0% | 987 |
| ATRO@2004-01-02 | ATRO | -0.293% | -31.4% | 1890 |
| TLRY@2018-07-19 | TLRY | 0.288% | 30.8% | 588 |
| CSU@2004-01-02 | CSU | 0.262% | 28.0% | 796 |
| BW@2015-07-01 | BW | 0.261% | 28.0% | 252 |
| BLI@2004-01-02 | BIG | -0.247% | -26.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.05058 | 109.7% | -5.5479% | -59.5% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.03747 | 65.4% | -2.4507% | -26.3% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.02842 | -71.0% | 2.0178% | 21.6% |  |
| 2021-07-27 | DNJR@2018-03-20 | BTBT | -0.06000 | -33.6% | 2.0159% | 21.6% |  |
| 2021-07-28 | DNJR@2018-03-20 | BTBT | -0.05167 | 35.8% | -1.8509% | -19.8% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | -0.04789 | -38.1% | 1.8237% | 19.5% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.02387 | -72.3% | 1.7261% | 18.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.02004 | 76.6% | -1.5349% | -16.5% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.02947 | 51.7% | -1.5230% | -16.3% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.03417 | 43.3% | -1.4805% | -15.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | -0.40 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **53,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
