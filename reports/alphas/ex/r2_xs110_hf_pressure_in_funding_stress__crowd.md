# r2_xs110_hf_pressure_in_funding_stress__crowd

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (c) crowding term only: -rk(C) on sessions with S > 1, none elsewhere.

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.28% / 0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.59 |
| residual Sharpe after momentum and reversal | 0.71 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.59 |
| rank IC x 100 | 0.13 | 0.13 |
| IC t-stat | 0.37 | 0.42 |
| P&L t-stat, gross, unsmoothed | 1.38 | 1.43 |
| Sharpe, gross, best-net half-life | 0.34 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.08 |
| best-net half-life | 2 | 5 |
| style R² | 0.11 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.60 | **0.71** | -0.03 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.60 | 0.71 | -0.03 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.06 | 0.02 | -0.07 | -0.07 | -0.16 | 0.22 | -0.09 | -0.01 | 0.16 | 0.11 | 0.08 | 0.06 | -0.10 | 0.11 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.60 | -0.12% | 0.64% | 5.1% |
| 2 | -0.07 | 0.34 | -0.07% | 0.40% | 3.2% |
| 5 | -0.15 | 0.20 | -0.18% | 0.36% | 2.9% |
| 10 | -0.21 | 0.11 | -0.29% | 0.34% | 2.7% |
| 20 | -0.45 | -0.15 | -0.69% | 0.32% | 2.6% |
| 40 | -0.76 | -0.48 | -1.29% | 0.29% | 2.3% |
| 60 | -0.68 | -0.41 | -1.18% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.52 | 0.52 | 0.23 | 0.28 | 0.40 | 0.32 | 0.19 | 0.08 | 0.04 | 0.19 | 0.21 | 0.33 | 0.14 | 0.12 | 0.28 | 0.02 | 0.06 | 0.12 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.26 | -0.39 | -3.25 | -0.39 | -3.25 | -0.77 | -1.79 |
| 2014 | 0.38 | 0.35 | -1.18 | 0.35 | -1.18 | 0.51 | -0.23 |
| 2015 | -1.18 | -0.94 | -2.23 | -0.94 | -2.23 | 0.41 | -0.33 |
| 2016 | 2.26 | 2.59 | 1.98 | 2.59 | 1.98 | 2.42 | 2.05 |
| 2017 | -1.43 | -1.07 | -2.70 | -1.07 | -2.70 | -2.70 | -3.68 |
| 2018 | -0.18 | -0.61 | -1.77 | -0.61 | -1.77 | -0.88 | -1.40 |
| 2019 | -0.16 | 1.26 | 0.00 | 1.26 | 0.00 | 1.32 | 0.76 |
| 2020 | 1.35 | 2.03 | 1.79 | 2.03 | 1.79 | 0.98 | 0.82 |
| 2021 | -2.21 | -1.19 | -2.00 | -1.19 | -2.00 | -1.36 | -1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.60

- Top 1% of name-days: 84% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.55% against 0.55%).
- Against the market: long side 0.27% a year (Sharpe 0.50), short side 0.28% (Sharpe 0.60; positive = its names lagged the market); long share 48%. Raw: long 1.85%, short -1.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.07% | 0.13 | 0.04 |
| mid | 48% | 0.26% | 0.62 | 0.04 |
| high | 40% | 0.22% | 0.49 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ISIS@2004-01-02 | IONS | 0.016% | 2.9% | 280 |
| INCY@2004-01-02 | INCY | -0.014% | -2.5% | 280 |
| NNBR@2004-02-06 | NNBR | -0.013% | -2.3% | 186 |
| ICPT@2012-10-11 | ICPT | 0.013% | 2.3% | 260 |
| NLNK@2011-11-11 | NLNK | 0.012% | 2.3% | 150 |
| MLNX@2007-02-08 | MLNX | -0.012% | -2.2% | 270 |
| BRY@2018-07-26 | BRY | 0.012% | 2.2% | 29 |
| TSRA@2004-01-02 | XPER | -0.012% | -2.1% | 280 |
| CWH@2016-10-07 | CWH | 0.011% | 2.0% | 149 |
| FXCM@2010-12-02 | FXCM | -0.011% | -2.0% | 50 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00103 | -87.3% | -0.0896% | -1.6% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00079 | 99.8% | -0.0788% | -1.4% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | 0.00136 | 55.9% | 0.0759% | 1.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00111 | 66.2% | 0.0734% | 1.3% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | 0.00127 | 56.7% | 0.0721% | 1.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00086 | 78.6% | 0.0673% | 1.2% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00080 | 81.6% | -0.0657% | -1.2% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | 0.00110 | 59.3% | 0.0650% | 1.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00088 | -71.0% | 0.0625% | 1.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00066 | -92.8% | -0.0615% | -1.1% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.43 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **72,172**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
