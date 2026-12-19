# r2_fq90_profit_threshold_cross__fcf_up

Free-cash-flow crossing, up-events only.

Family FU-Q, catalogue idea FQ90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.07 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1816% / 48% / 429% |
| rank IC (1 session ahead), mean | 0.0084 |
| IC information ratio, annualised | 1.14 |
| IC t-stat (Newey-West, 10 lags) | 2.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0101 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.19 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.25% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / -0.28% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | -0.00 |
| residual Sharpe after momentum and reversal | -0.07 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.01 |
| rank IC x 100 | 0.84 | 0.05 |
| IC t-stat | 2.28 | 0.15 |
| P&L t-stat, gross, unsmoothed | 0.19 | -0.01 |
| Sharpe, gross, best-net half-life | 0.06 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.12 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **-0.07** | 0.14 | 0.02 | 0.07 |
| unsmoothed (h0) | 0.06 | -0.07 | 0.14 | 0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.10 | 0.14 | 0.00 | -0.05 | 0.05 | 0.27 | -0.05 | 0.12 | -0.04 | -0.14 | -0.11 | -0.09 | -0.09 | 0.24 | 0.13 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.06 | -0.25% | 0.31% | 2.5% |
| 2 | -0.21 | -0.06 | -0.51% | 0.27% | 2.1% |
| 5 | -0.31 | -0.17 | -0.78% | 0.26% | 2.1% |
| 10 | -0.33 | -0.20 | -0.86% | 0.24% | 1.9% |
| 20 | -0.31 | -0.17 | -0.81% | 0.24% | 1.9% |
| 40 | -0.34 | -0.21 | -0.94% | 0.24% | 1.9% |
| 60 | -0.48 | -0.34 | -1.35% | 0.25% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.84 | 0.83 | 0.83 | 0.75 | 0.81 | 0.73 | 0.51 | 0.57 | 0.66 | 0.63 | 0.52 | 0.49 | 0.49 | 0.60 | 0.48 | 0.43 | 0.71 | 0.65 | 0.64 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | -4.66 | -0.61 | -1.16 | -0.61 | -1.16 | -0.61 | -1.16 |
| 2015 | 1.96 | 0.81 | 0.59 | 0.81 | 0.59 | 0.81 | 0.59 |
| 2016 | -0.02 | -0.63 | -0.87 | -0.63 | -0.87 | -0.63 | -0.87 |
| 2017 | 0.42 | 0.94 | 0.65 | 0.94 | 0.65 | 0.94 | 0.65 |
| 2018 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2019 | 1.79 | 1.21 | 1.03 | 1.21 | 1.03 | 1.21 | 1.03 |
| 2020 | 0.32 | -0.86 | -1.04 | -0.86 | -1.04 | -0.86 | -1.04 |
| 2021 | 1.57 | 0.13 | -0.09 | 0.13 | -0.09 | 0.13 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: 1816% of the gross P&L (48% of the absolute contributions); top 10 names: 429%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.24% against 0.14%).
- Against the market: long side 0.42% a year (Sharpe 0.15), short side -0.28% (Sharpe -0.18; positive = its names lagged the market); long share 299%. Raw: long 4.43%, short -4.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 197% | 0.28% | 0.18 | 0.11 |
| mid | 389% | 0.55% | 0.34 | 0.11 |
| high | -486% | -0.69% | -0.50 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.214% | 150.2% | 507 |
| GME@2004-01-02 | GME | -0.191% | -133.9% | 722 |
| MRNA@2018-12-07 | MRNA | 0.169% | 118.6% | 353 |
| TRGP@2010-12-07 | TRGP | 0.153% | 107.7% | 805 |
| CATS@2017-04-26 | OTRK | -0.146% | -102.6% | 293 |
| ATW@2004-01-02 | ATW | 0.142% | 100.0% | 326 |
| RDFN@2017-07-28 | RDFN | 0.139% | 97.8% | 479 |
| UNT@2004-01-02 | UNT | 0.131% | 91.7% | 452 |
| SAGE@2014-07-18 | SAGE | -0.121% | -85.3% | 781 |
| MBI@2004-01-02 | MBI | 0.121% | 84.8% | 805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.02206 | 60.6% | 1.3373% | 94.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.01726 | 64.9% | 1.1196% | 78.8% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.02142 | -40.8% | -0.8737% | -61.5% |  |
| 2015-05-12 | NLNK@2011-11-11 | NLNK | 0.02120 | -29.9% | -0.6338% | -44.6% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | 0.01406 | -44.5% | -0.6256% | -44.0% |  |
| 2021-12-16 | QURE@2014-02-05 | QURE | 0.02036 | -29.6% | -0.6026% | -42.4% |  |
| 2021-03-02 | NVTL@2004-01-02 | INSG | 0.01938 | -29.6% | -0.5739% | -40.4% |  |
| 2017-04-04 | CONN@2004-01-02 | CONN | 0.01965 | 29.0% | 0.5698% | 40.1% |  |
| 2016-04-28 | TXTR@2013-06-07 | TXTR | 0.01828 | 30.7% | 0.5615% | 39.5% |  |
| 2017-05-02 | AMD@2004-01-02 | AMD | 0.02233 | -24.2% | -0.5410% | -38.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.92 | 0.74 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **91,415**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
