# r2_fc31_cfo_resid_10q__h2_n100

__h2 with the count rule at 100 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.24** |
| Sharpe, gross, unsmoothed | 2.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.26 / 2.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.29 / 2.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 11% / 12% |
| rank IC (1 session ahead), mean | 0.0093 |
| IC information ratio, annualised | 7.08 |
| IC t-stat (Newey-West, 10 lags) | 6.66 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0299 / 7.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.24 | 2.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.24 | 2.15 |
| residual Sharpe after momentum and reversal | 2.26 | 2.17 |
| Sharpe, gross, returns clipped at ±30% | 2.29 | 2.20 |
| rank IC x 100 | 0.93 | 0.85 |
| IC t-stat | 6.66 | 5.98 |
| P&L t-stat, gross, unsmoothed | 5.31 | 5.18 |
| Sharpe, gross, best-net half-life | 0.67 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.24 | **2.26** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 2.24 | 2.26 | 0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | 0.02 | -0.00 | 0.00 | -0.06 | 0.29 | 0.06 | 0.11 | 0.03 | -0.11 | -0.16 | -0.04 | -0.12 | 0.16 | 0.11 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 2.24 | -0.02% | 2.76% | 21.9% |
| 2 | 0.11 | 1.76 | 0.11% | 1.56% | 12.4% |
| 5 | -0.00 | 1.45 | -0.00% | 1.33% | 10.6% |
| 10 | -0.20 | 1.10 | -0.22% | 1.29% | 10.2% |
| 20 | -0.40 | 0.66 | -0.49% | 1.10% | 8.8% |
| 40 | 0.18 | 0.61 | 0.27% | 0.42% | 3.3% |
| 60 | 0.26 | 0.67 | 0.42% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.93 | 0.40 | 0.25 | 0.27 | 0.38 | 0.22 | 0.22 | 0.24 | 0.09 | 0.37 | 0.27 | 0.04 | 0.05 | 0.04 | 0.15 | 0.19 | 0.17 | 0.07 | 0.15 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 1.04 | -1.64 | 1.04 | -1.64 | 2.53 | 1.92 |
| 2013 | 0.93 | 2.73 | 0.37 | 2.73 | 0.37 | 1.35 | 0.77 |
| 2014 | 0.76 | 1.91 | -0.27 | 1.91 | -0.27 | 0.25 | -0.26 |
| 2015 | 0.70 | 2.26 | -0.15 | 2.26 | -0.15 | 1.97 | 1.54 |
| 2016 | 1.73 | 2.89 | 0.76 | 2.89 | 0.76 | -0.71 | -1.16 |
| 2017 | 2.22 | 4.89 | 3.12 | 4.89 | 3.12 | 0.63 | 0.26 |
| 2018 | 1.27 | 2.90 | 0.45 | 2.90 | 0.45 | 2.42 | 2.02 |
| 2019 | 0.69 | 2.11 | -0.63 | 2.11 | -0.63 | 0.28 | -0.08 |
| 2020 | 0.33 | 1.01 | -0.97 | 1.01 | -0.97 | -1.45 | -1.81 |
| 2021 | 0.13 | 0.48 | -1.62 | 0.48 | -1.62 | 1.42 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.24

- Top 1% of name-days: 19% of the gross P&L (11% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 2.29 (return a year 2.75% against 2.78%).
- Against the market: long side 1.81% a year (Sharpe 1.83), short side 0.97% (Sharpe 0.99; positive = its names lagged the market); long share 65%. Raw: long 2.66%, short 0.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 1.43% | 1.69 | 0.05 |
| mid | 25% | 0.70% | 1.04 | 0.05 |
| high | 24% | 0.66% | 1.07 | 0.06 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRBP@2015-04-16 | CRBP | 0.068% | 2.4% | 21 |
| VNDA@2006-04-12 | VNDA | -0.059% | -2.1% | 56 |
| ONE@2010-06-17 | ONE | 0.050% | 1.8% | 6 |
| CRAY@2004-01-02 | CRAY | 0.044% | 1.6% | 38 |
| ENDP@2004-01-02 | ENDP | 0.041% | 1.5% | 42 |
| ORB@2004-01-02 | ORB | 0.041% | 1.5% | 15 |
| ISIS@2004-01-02 | IONS | 0.040% | 1.4% | 76 |
| ARWR@2004-09-03 | ARWR | 0.039% | 1.4% | 25 |
| MGNX@2013-10-10 | MGNX | 0.038% | 1.4% | 50 |
| UTHR@2004-01-02 | UTHR | 0.036% | 1.3% | 68 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00561 | 95.9% | -0.5385% | -1.9% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | 0.01039 | 51.3% | 0.5328% | 1.9% |  |
| 2014-05-15 | ONE@2010-06-17 | ONE | -0.01775 | -24.9% | 0.4410% | 1.6% |  |
| 2014-04-29 | ORB@2004-01-02 | ORB | 0.02346 | 16.5% | 0.3876% | 1.4% |  |
| 2013-04-30 | OIS@2004-01-02 | OIS | 0.02023 | 16.7% | 0.3388% | 1.2% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00381 | -75.5% | 0.2873% | 1.0% |  |
| 2021-02-22 | SM@2004-01-02 | SM | 0.01522 | 18.4% | 0.2796% | 1.0% |  |
| 2020-05-07 | CAP@2007-05-16 | CAI | 0.01338 | 20.7% | 0.2770% | 1.0% |  |
| 2016-08-04 | RYAM@2014-06-30 | RYAM | 0.01374 | -18.4% | -0.2534% | -0.9% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | -0.00679 | -35.7% | 0.2421% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.30 | 0.67 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **74,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
