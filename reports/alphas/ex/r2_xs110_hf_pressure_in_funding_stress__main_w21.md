# r2_xs110_hf_pressure_in_funding_stress__main_w21

Hedge-fund holder pressure in funding stress: P = OW46's ORTH(HP[HF, LEV, w]); C = OWC5, log(1 + HF value price-updated to t-1 / 63-session dollar volume) ranked within market-cap deciles; S = mean z (own trailing 252 sessions) of the 21-session change in BAA10Y, VIX and VIX / VIX3M, closes to t-1; (a) with OW46's main at w = 21 (all HF advisers, winning holders).

Family XS, catalogue idea XS110; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.60 / 1.60 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.42 / 1.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 16% / 8% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 3.63 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.00 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.80% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.31 |
| residual Sharpe after momentum and reversal | 1.60 | 1.38 |
| Sharpe, gross, returns clipped at ±30% | 1.42 | 1.27 |
| rank IC x 100 | 0.32 | 0.30 |
| IC t-stat | 3.63 | 3.07 |
| P&L t-stat, gross, unsmoothed | 4.13 | 3.96 |
| Sharpe, gross, best-net half-life | 0.71 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.45 | **1.60** | 0.06 | -0.12 | 0.05 |
| unsmoothed (h0) | 1.45 | 1.60 | 0.06 | -0.12 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | 0.00 | 0.23 | 0.02 | -0.07 | 0.18 | 0.42 | 0.01 | 0.32 | 0.01 | -0.33 | -0.29 | -0.42 | -0.29 | 0.30 | 0.38 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 1.45 | -2.27% | 5.28% | 41.9% |
| 2 | -0.15 | 0.95 | -0.33% | 2.22% | 17.6% |
| 5 | -0.10 | 0.67 | -0.22% | 1.45% | 11.5% |
| 10 | -0.02 | 0.59 | -0.04% | 1.07% | 8.5% |
| 20 | 0.13 | 0.61 | 0.27% | 0.79% | 6.3% |
| 40 | 0.26 | 0.66 | 0.57% | 0.60% | 4.8% |
| 60 | 0.36 | 0.71 | 0.80% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.24 | 0.19 | 0.14 | 0.08 | 0.04 | 0.03 | 0.02 | 0.00 | -0.02 | -0.06 | 0.06 | 0.05 | 0.03 | -0.01 | 0.02 | 0.09 | 0.12 | 0.11 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.38 | -2.00 | 2.38 | -2.00 | 0.83 | 0.24 |
| 2013 | -0.35 | -0.51 | -4.50 | -0.51 | -4.50 | 0.05 | -0.48 |
| 2014 | 0.47 | 3.13 | -0.16 | 3.13 | -0.16 | 1.71 | 1.27 |
| 2015 | 0.41 | 0.49 | -1.63 | 0.49 | -1.63 | 0.94 | 0.71 |
| 2016 | 0.30 | 0.57 | -1.93 | 0.57 | -1.93 | -1.19 | -1.58 |
| 2017 | 0.14 | 1.44 | -1.19 | 1.44 | -1.19 | 1.01 | 0.63 |
| 2018 | 0.57 | 1.91 | -1.33 | 1.91 | -1.33 | 0.83 | 0.47 |
| 2019 | 0.37 | 1.01 | -1.74 | 1.01 | -1.74 | 0.80 | 0.37 |
| 2020 | 0.60 | 2.13 | 0.89 | 2.13 | 0.89 | 1.59 | 1.34 |
| 2021 | 0.46 | 2.51 | -0.06 | 2.51 | -0.06 | 0.13 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.45

- Top 1% of name-days: 79% of the gross P&L (16% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.42 (return a year 3.10% against 3.26%).
- Against the market: long side 2.07% a year (Sharpe 0.95), short side 1.19% (Sharpe 0.89; positive = its names lagged the market); long share 63%. Raw: long 9.95%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.73% | 0.57 | 0.36 |
| mid | 52% | 1.68% | 1.36 | 0.34 |
| high | 26% | 0.85% | 0.85 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RUN@2015-08-05 | RUN | 0.071% | 2.2% | 1294 |
| SNTA@2007-02-06 | MDGL | 0.063% | 1.9% | 1309 |
| AVM@2004-01-02 |  | 0.063% | 1.9% | 2232 |
| TRGP@2010-12-07 | TRGP | 0.063% | 1.9% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.058% | 1.8% | 685 |
| OMER@2009-10-08 | OMER | -0.054% | -1.7% | 1734 |
| PCG@2004-01-02 | PCG | -0.053% | -1.6% | 2517 |
| AUXL@2004-07-23 |  | 0.053% | 1.6% | 775 |
| MPET@2004-01-02 | TELL | -0.052% | -1.6% | 520 |
| AXK@2004-01-02 | AXDX | 0.051% | 1.6% | 1292 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00578 | 108.0% | 0.6245% | 1.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00419 | 84.2% | 0.3529% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3385% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00219 | 151.2% | 0.3307% | 1.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00368 | 71.9% | 0.2645% | 0.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00249 | 101.1% | 0.2515% | 0.8% |  |
| 2021-12-21 | CTMX@2015-10-08 | CTMX | 0.00616 | -40.0% | -0.2464% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00193 | 119.6% | 0.2307% | 0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00270 | -84.5% | -0.2284% | -0.7% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00185 | 120.1% | -0.2220% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.37 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **72,949**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
