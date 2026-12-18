# r2_in10_buy_dip__ctr1

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale: purchases above 1 bp count for, smaller ones against) on the events with Z <= -2, L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 54% / 45% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.31 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0157 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -2.19 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 7.8% |
| cost-model cost a year | 6.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.42% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.55 |
| residual Sharpe after momentum and reversal | 0.47 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.59 |
| rank IC x 100 | -0.24 | -1.16 |
| IC t-stat | -0.31 | -1.73 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.90 |
| Sharpe, gross, best-net half-life | 0.44 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | 0.25 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.47** | -0.04 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.44 | 0.47 | -0.04 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.04 | 0.06 | -0.05 | 0.05 | 0.01 | -0.05 | 0.05 | 0.07 | -0.05 | 0.00 | 0.01 | -0.09 | -0.07 | -0.04 | 0.03 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.44 | 0.01% | 0.98% | 7.8% |
| 2 | -0.82 | -0.47 | -2.12% | 0.81% | 6.4% |
| 5 | -0.99 | -0.66 | -2.65% | 0.76% | 6.0% |
| 10 | -0.23 | 0.06 | -0.77% | 0.79% | 6.3% |
| 20 | -0.89 | -0.64 | -3.28% | 0.70% | 5.6% |
| 40 | -0.58 | -0.36 | -1.88% | 0.45% | 3.6% |
| 60 | -0.68 | -0.46 | -2.15% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.45 | 0.20 | 0.48 | 0.37 | 0.36 | 0.21 | -0.05 | 0.39 | 0.65 | 1.25 | 1.51 | 1.99 | 1.76 | 1.17 | 1.43 | 1.52 | 1.35 | 1.08 | 0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.12 | -0.30 | -0.70 | -0.30 | -0.70 | -0.30 | -0.70 |
| 2023 | -0.64 | 1.51 | 1.01 | 1.51 | 1.01 | 1.51 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: 100% of the gross P&L (54% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.22% against 1.07%).
- Against the market: long side 0.64% a year (Sharpe 0.22), short side 0.42% (Sharpe 0.18; positive = its names lagged the market); long share 60%. Raw: long 4.50%, short -3.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.55% | 0.28 | 0.12 |
| mid | -46% | -0.49% | -0.29 | 0.10 |
| high | 94% | 1.00% | 0.49 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IHRT@2019-07-18 | IHRT | -0.438% | -41.1% | 100 |
| BLI@2004-01-02 | BIG | 0.403% | 37.7% | 142 |
| CVNA@2017-04-28 | CVNA | -0.387% | -36.2% | 167 |
| NSTG@2013-06-26 | NSTG | -0.355% | -33.3% | 134 |
| IPOE@2020-11-30 | SOFI | 0.345% | 32.3% | 162 |
| FARO@2004-01-02 | FARO | 0.340% | 31.8% | 167 |
| SCSS@2004-01-02 | SNBR | 0.312% | 29.2% | 167 |
| GSAH@2018-07-30 | VRT | -0.285% | -26.7% | 167 |
| ZNTL@2020-04-03 | ZNTL | 0.276% | 25.8% | 167 |
| GCO@2004-01-02 | GCO | 0.273% | 25.6% | 167 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-07 | CVNA@2017-04-28 | CVNA | 0.02389 | -42.9% | -1.0254% | -48.3% |  |
| 2022-12-08 | CVNA@2017-04-28 | CVNA | 0.02665 | 29.5% | 0.7861% | 37.0% |  |
| 2022-11-10 | CVNA@2017-04-28 | CVNA | 0.02039 | 31.6% | 0.6447% | 30.4% |  |
| 2022-06-13 | MSTR@2004-01-02 | MSTR | 0.01743 | -25.2% | -0.4388% | -20.7% |  |
| 2022-11-11 | CDLX@2018-02-09 | CDLX | 0.01871 | 23.1% | 0.4323% | 20.4% |  |
| 2022-12-05 | LBIO@2015-02-26 | IOVA | -0.02369 | 17.4% | -0.4121% | -19.4% |  |
| 2023-12-13 | ZNTL@2020-04-03 | ZNTL | 0.02225 | 18.3% | 0.4078% | 19.2% |  |
| 2023-06-06 | BLI@2004-01-02 | BIG | 0.01373 | 26.8% | 0.3676% | 17.3% |  |
| 2023-03-21 | WAL@2005-06-30 | WAL | -0.02326 | 15.0% | -0.3481% | -16.4% |  |
| 2022-11-11 | CVNA@2017-04-28 | CVNA | 0.01781 | 18.9% | 0.3369% | 15.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.76 | -1.33 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **3,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
