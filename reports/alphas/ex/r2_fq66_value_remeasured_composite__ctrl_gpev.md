# r2_fq66_value_remeasured_composite__ctrl_gpev

Control (FQ66 component, FQ50b): within-industry rank of (TTM gross profit - stock pay) / EV; ex-financials.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 12% / -138% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.71 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0032 / -1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / -0.97% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 58% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.23 |
| residual Sharpe after momentum and reversal | 0.49 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.21 |
| rank IC x 100 | -0.32 | -0.42 |
| IC t-stat | -1.71 | -1.86 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.71 |
| Sharpe, gross, best-net half-life | 0.08 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.05 |
| best-net half-life | 2 | 0 |
| style R² | 0.74 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.49** | -0.53 | 0.02 | 0.45 |
| unsmoothed (h0) | 0.13 | 0.49 | -0.53 | 0.02 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.05 | -0.41 | -0.05 | 0.10 | -0.12 | -0.65 | 0.02 | -0.49 | 0.01 | 0.42 | 0.42 | 0.53 | 0.43 | -0.40 | 0.74 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.13 | -0.37% | 0.60% | 4.7% |
| 2 | -0.09 | 0.08 | -0.34% | 0.36% | 2.9% |
| 5 | -0.11 | 0.04 | -0.41% | 0.31% | 2.4% |
| 10 | -0.14 | 0.01 | -0.48% | 0.29% | 2.3% |
| 20 | -0.16 | -0.02 | -0.58% | 0.27% | 2.2% |
| 40 | -0.19 | -0.04 | -0.67% | 0.27% | 2.1% |
| 60 | -0.19 | -0.04 | -0.67% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.33 | -0.34 | -0.35 | -0.36 | -0.36 | -0.37 | -0.37 | -0.38 | -0.38 | -0.38 | -0.39 | -0.40 | -0.41 | -0.40 | -0.41 | -0.42 | -0.42 | -0.42 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.79 | 0.37 | 0.79 | 0.37 | 0.69 | 0.39 |
| 2013 | 0.39 | 0.93 | 0.50 | 0.93 | 0.50 | 0.88 | 0.56 |
| 2014 | 0.51 | 1.50 | 1.11 | 1.50 | 1.11 | 1.49 | 1.21 |
| 2015 | -0.80 | -0.24 | -0.52 | -0.24 | -0.52 | -0.31 | -0.51 |
| 2016 | 0.80 | 2.00 | 1.69 | 2.00 | 1.69 | 1.98 | 1.76 |
| 2017 | -0.77 | -1.18 | -1.48 | -1.18 | -1.48 | -1.26 | -1.47 |
| 2018 | -1.00 | -1.04 | -1.30 | -1.04 | -1.30 | -1.13 | -1.31 |
| 2019 | -1.01 | 0.11 | -0.11 | 0.11 | -0.11 | 0.10 | -0.06 |
| 2020 | -1.68 | -1.21 | -1.37 | -1.21 | -1.37 | -1.37 | -1.49 |
| 2021 | 0.35 | 1.35 | 1.19 | 1.35 | 1.19 | 1.35 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: -138%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.46% against 0.47%).
- Against the market: long side 1.37% a year (Sharpe 0.78), short side -0.89% (Sharpe -0.35; positive = its names lagged the market); long share 284%. Raw: long 9.25%, short -8.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 268% | 1.28% | 1.02 | 0.33 |
| mid | -48% | -0.23% | -0.13 | 0.34 |
| high | -121% | -0.57% | -0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.095% | -20.0% | 565 |
| IMMU@2004-01-02 |  | -0.075% | -15.8% | 921 |
| DXCM@2005-04-14 | DXCM | -0.069% | -14.4% | 2479 |
| EXAS@2004-01-02 | EXAS | -0.063% | -13.3% | 2466 |
| ENPH@2012-03-30 | ENPH | -0.062% | -13.1% | 989 |
| MPWR@2004-11-19 | MPWR | -0.062% | -13.0% | 2468 |
| UBNT@2011-10-14 | UI | -0.058% | -12.2% | 2307 |
| TWP@2004-01-02 | TREX | -0.057% | -12.1% | 2471 |
| AAON@2004-01-02 | AAON | -0.057% | -11.9% | 2466 |
| DPZ@2004-07-13 | DPZ | -0.056% | -11.8% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00203 | 172.2% | -0.3501% | -7.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00223 | 151.2% | -0.3365% | -7.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00186 | 130.0% | -0.2425% | -5.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00223 | 92.5% | -0.2062% | -4.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00206 | 97.6% | -0.2010% | -4.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00114 | 170.8% | -0.1950% | -4.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00194 | 99.8% | -0.1940% | -4.1% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00196 | -82.8% | 0.1621% | 3.4% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00163 | 98.0% | -0.1601% | -3.4% |  |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00217 | -72.3% | 0.1569% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.35 | -0.70 |

## Trials

Trials in this window, every evaluation counted: **76,400**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
