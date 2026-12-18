# r2_ps56_rev_gate_ac_lag__pos

PS56 main, the follow side only (rho > 0; zero elsewhere).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.30 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 600% / 18% / -87% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.86 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -2.28 |
| annual return, net of 5 bps | -2.95% |
| daily turnover | 17.4% |
| cost-model cost a year | 7.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.60% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.16 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.41 | -0.16 |
| residual Sharpe after momentum and reversal | -0.12 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | -0.30 | -0.20 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.37 | 0.43 |
| P&L t-stat, gross, unsmoothed | -1.24 | -0.57 |
| Sharpe, gross, best-net half-life | -0.15 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.71 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.15 | **-0.12** | 0.49 | -0.37 | 0.58 |
| unsmoothed (h0) | -0.41 | 0.14 | -0.02 | -0.41 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.31 | -0.01 | 0.10 | -0.04 | -0.17 | 0.57 | 0.36 | 0.26 | 0.29 | -0.26 | -0.34 | -0.23 | -0.25 | 0.18 | 0.58 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.80 | -0.41 | -15.94% | 14.72% | 116.8% |
| 2 | -4.07 | -0.71 | -12.73% | 10.25% | 81.4% |
| 5 | -3.00 | -0.75 | -9.67% | 7.01% | 55.6% |
| 10 | -2.36 | -0.70 | -7.55% | 5.06% | 40.1% |
| 20 | -1.72 | -0.53 | -5.57% | 3.61% | 28.6% |
| 40 | -1.14 | -0.29 | -3.82% | 2.61% | 20.7% |
| 60 | -0.86 | -0.15 | -2.95% | 2.19% | 17.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.07 | -0.06 | 0.10 | -0.04 | -0.02 | -0.07 | 0.02 | 0.11 | -0.01 | -0.07 | 0.03 | -0.03 | 0.07 | 0.00 | 0.01 | -0.17 | 0.11 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -0.17 | -0.81 | -1.98 | -12.31 | -0.17 | -0.81 |
| 2013 | 0.03 | 0.13 | -1.25 | -0.76 | -12.84 | 0.13 | -1.25 |
| 2014 | 0.54 | 0.62 | -0.12 | 1.18 | -8.61 | 0.62 | -0.12 |
| 2015 | -0.33 | 1.82 | 1.13 | -0.73 | -8.90 | 1.82 | 1.13 |
| 2016 | 0.19 | -1.84 | -2.89 | 0.46 | -8.77 | -1.84 | -2.89 |
| 2017 | -0.26 | -0.93 | -2.02 | -0.80 | -10.45 | -0.93 | -2.02 |
| 2018 | 0.01 | -0.16 | -1.10 | -1.10 | -10.91 | -0.16 | -1.10 |
| 2019 | 0.49 | -1.57 | -2.54 | 0.66 | -7.89 | -1.57 | -2.54 |
| 2020 | -0.16 | -0.51 | -0.89 | -1.43 | -4.39 | -0.51 | -0.89 |
| 2021 | -0.02 | 0.32 | -0.33 | 0.61 | -4.37 | 0.32 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.15

- Top 1% of name-days: 600% of the gross P&L (18% of the absolute contributions); top 10 names: -87%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.94% against -0.51%).
- Against the market: long side 0.09% a year (Sharpe 0.04), short side -0.60% (Sharpe -0.32; positive = its names lagged the market); long share -18%. Raw: long 7.94%, short -8.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | -0.24% | -0.18 | 0.34 |
| mid | -18% | 0.09% | 0.05 | 0.34 |
| high | 72% | -0.37% | -0.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.269% | -52.7% | 2328 |
| ICPT@2012-10-11 | ICPT | 0.226% | -44.2% | 2014 |
| MVIS@2004-01-02 | MVIS | 0.112% | -21.9% | 232 |
| APHA@2018-11-02 |  | 0.084% | -16.4% | 143 |
| AMC@2013-12-18 | AMC | -0.074% | 14.5% | 1491 |
| STRP@2013-08-01 |  | 0.068% | -13.3% | 565 |
| CRBP@2015-04-16 | CRBP | -0.062% | 12.2% | 859 |
| GERN@2004-01-02 | GERN | -0.062% | 12.2% | 81 |
| IDIX@2004-07-22 |  | -0.058% | 11.4% | 229 |
| AIMT@2015-08-06 |  | -0.056% | 10.9% | 945 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01456 | 199.7% | 2.9081% | -57.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00753 | 281.1% | 2.1161% | -41.5% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00843 | 85.8% | 0.7237% | -14.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.01506 | -41.2% | -0.6206% | 12.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00480 | 109.7% | -0.5266% | 10.3% |  |
| 2012-01-09 | IDIX@2004-07-22 | IDIX | -0.01415 | 37.0% | -0.5237% | 10.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00808 | 61.6% | 0.4977% | -9.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00275 | 171.6% | -0.4727% | 9.3% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.01307 | 30.8% | -0.4023% | 7.9% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.01832 | -20.0% | -0.3665% | 7.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 75% of the gross P&L (14% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -1.04% against -0.97%).
- Against the market: long side -0.51% a year (Sharpe -0.40), short side -0.46% (Sharpe -0.35; positive = its names lagged the market); long share 53%. Raw: long 7.37%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | -0.24% | -0.25 | 0.33 |
| mid | 35% | -0.34% | -0.28 | 0.33 |
| high | 40% | -0.38% | -0.37 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.107% | -11.1% | 2285 |
| RAD@2004-01-02 | RAD | 0.038% | -3.9% | 1488 |
| OSTK@2004-01-02 | OSTK | 0.033% | -3.4% | 2180 |
| PCRX@2011-02-03 | PCRX | 0.033% | -3.4% | 2346 |
| SCTY@2012-12-13 |  | 0.033% | -3.4% | 751 |
| TWOU@2014-03-28 | TWOU | 0.033% | -3.4% | 1595 |
| ARIA@2004-01-02 |  | 0.030% | -3.1% | 1251 |
| ARNA@2004-01-02 | ARNA | -0.030% | 3.1% | 1614 |
| ITCI@2014-01-31 | ITCI | -0.030% | 3.0% | 1595 |
| RRC@2004-01-02 | RRC | -0.029% | 3.0% | 2330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00128 | 281.1% | 0.3588% | -3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00162 | 171.6% | -0.2779% | 2.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00263 | 103.9% | 0.2734% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00175 | 134.8% | 0.2356% | -2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00120 | 193.5% | -0.2320% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00103 | 199.7% | 0.2066% | -2.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00173 | 92.7% | 0.1604% | -1.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00214 | 67.9% | 0.1455% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00084 | 172.2% | 0.1443% | -1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00147 | 95.1% | 0.1399% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | -0.04 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **65,781**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
