# r2_ps31_ats_signed_move__1530_perp_k1_bot

__1530_perp_k1 within the less liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.68** |
| Sharpe, gross, unsmoothed | 1.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.63 / 1.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.65 / 1.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 12% / 4% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.98 |
| IC t-stat (Newey-West, 10 lags) | 6.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 6.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.55 |
| Sharpe, net, traded one session later | -1.00 |
| Sharpe, net of the cost model ($100M) | -4.05 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 15.9% |
| cost-model cost a year | 7.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.32% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.68 | 1.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.68 | 1.68 |
| residual Sharpe after momentum and reversal | 1.63 | 1.63 |
| Sharpe, gross, returns clipped at ±30% | 1.65 | 1.65 |
| rank IC x 100 | 0.28 | 0.26 |
| IC t-stat | 6.05 | 5.60 |
| P&L t-stat, gross, unsmoothed | 5.19 | 5.38 |
| Sharpe, gross, best-net half-life | 0.47 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.61 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.68 | **1.63** | -0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | 1.68 | 1.63 | -0.02 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.15 | 0.14 | -0.01 | -0.05 | 0.25 | -0.14 | -0.24 | -0.01 | -0.05 | 0.01 | 0.07 | -0.05 | 0.06 | 0.07 | 0.16 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.55 | 1.68 | -14.16% | 16.68% | 132.4% |
| 2 | -4.15 | 1.47 | -7.52% | 9.92% | 78.7% |
| 5 | -2.60 | 1.22 | -4.73% | 6.69% | 53.1% |
| 10 | -1.81 | 1.02 | -3.24% | 4.80% | 38.1% |
| 20 | -1.28 | 0.80 | -2.25% | 3.41% | 27.1% |
| 40 | -0.95 | 0.57 | -1.67% | 2.42% | 19.2% |
| 60 | -0.79 | 0.47 | -1.41% | 2.00% | 15.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.02 | -0.06 | 0.01 | 0.01 | 0.04 | 0.00 | 0.00 | 0.02 | -0.00 | -0.06 | -0.01 | 0.01 | -0.05 | -0.00 | -0.03 | -0.08 | 0.06 | 0.00 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.22 | -11.67 | 1.22 | -11.67 | -1.40 | -2.92 |
| 2013 | 0.27 | 0.12 | -13.52 | 0.12 | -13.52 | 0.23 | -1.38 |
| 2014 | 0.27 | 1.47 | -11.41 | 1.47 | -11.41 | -0.01 | -1.21 |
| 2015 | 0.22 | 0.13 | -10.31 | 0.13 | -10.31 | -0.51 | -1.59 |
| 2016 | 0.02 | 1.08 | -8.59 | 1.08 | -8.59 | 1.89 | 0.47 |
| 2017 | 0.42 | 3.09 | -9.10 | 3.09 | -9.10 | -0.50 | -2.04 |
| 2018 | 0.54 | 5.25 | -5.38 | 5.25 | -5.38 | 1.02 | -0.51 |
| 2019 | 0.09 | 0.40 | -10.42 | 0.40 | -10.42 | 0.63 | -1.06 |
| 2020 | 0.24 | 0.65 | -5.84 | 0.65 | -5.84 | 1.44 | 0.59 |
| 2021 | 0.40 | 4.21 | -5.99 | 4.21 | -5.99 | 1.40 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.68

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.65 (return a year 2.56% against 2.78%).
- Against the market: long side 1.43% a year (Sharpe 0.73), short side 1.35% (Sharpe 0.70; positive = its names lagged the market); long share 51%. Raw: long 9.31%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 2.11% | 1.52 | 0.67 |
| mid | 24% | 0.67% | 0.69 | 0.33 |
| high | -0% | -0.00% | -0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.076% | 2.7% | 2496 |
| AMHC@2004-01-02 | TVTY | -0.061% | -2.2% | 2488 |
| STRP@2013-08-01 |  | 0.053% | 1.9% | 455 |
| SRNE@2013-10-25 | SRNE | -0.052% | -1.9% | 495 |
| HTI@2004-11-01 | HALO | -0.051% | -1.9% | 2216 |
| OVAS@2013-04-30 | OVAS | -0.051% | -1.8% | 367 |
| GES@2004-01-02 | GES | 0.050% | 1.8% | 1742 |
| ITCI@2014-01-31 | ITCI | 0.048% | 1.7% | 1383 |
| HEES@2006-01-31 | HEES | 0.047% | 1.7% | 2377 |
| ATRO@2004-01-02 | ATRO | 0.047% | 1.7% | 1796 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00294 | 146.0% | 0.4296% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00217 | 171.6% | -0.3715% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00207 | 151.2% | 0.3127% | 1.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00182 | 130.4% | 0.2372% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2363% | -0.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00230 | 92.6% | 0.2133% | 0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00194 | 109.7% | 0.2126% | 0.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00221 | 95.9% | -0.2122% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00154 | 130.0% | 0.2000% | 0.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00222 | 89.7% | 0.1989% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.21 | -3.02 |

## Trials

Trials in this window, every evaluation counted: **30,802**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
