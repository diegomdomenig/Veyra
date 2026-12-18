# r2_ps31_ats_signed_move__1530_perp_k1_top

__1530_perp_k1 within the more liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 12% / -9% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -10.66 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -1.60% |
| daily turnover | 15.6% |
| cost-model cost a year | 2.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.56 |
| residual Sharpe after momentum and reversal | 0.44 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.61 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 2.24 | 2.37 |
| P&L t-stat, gross, unsmoothed | 1.77 | 1.78 |
| Sharpe, gross, best-net half-life | 0.34 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.44** | 0.02 | 0.07 | 0.03 |
| unsmoothed (h0) | 0.59 | 0.44 | 0.02 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.15 | 0.31 | -0.02 | -0.06 | 0.23 | 0.14 | -0.29 | 0.17 | -0.05 | -0.14 | -0.01 | -0.11 | -0.06 | 0.23 | 0.24 | -1.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.66 | 0.59 | -16.06% | 16.70% | 132.5% |
| 2 | -5.36 | 0.53 | -9.30% | 9.97% | 79.1% |
| 5 | -3.47 | 0.52 | -6.08% | 6.74% | 53.5% |
| 10 | -2.33 | 0.55 | -4.12% | 4.85% | 38.5% |
| 20 | -1.55 | 0.51 | -2.77% | 3.43% | 27.2% |
| 40 | -1.06 | 0.42 | -1.91% | 2.41% | 19.2% |
| 60 | -0.88 | 0.34 | -1.60% | 1.97% | 15.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | -0.01 | 0.02 | 0.04 | -0.04 | 0.05 | 0.03 | -0.04 | -0.03 | 0.00 | -0.01 | -0.01 | 0.09 | 0.08 | 0.00 | -0.05 | 0.06 | 0.06 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.91 | -12.49 | 0.91 | -12.49 | 1.27 | -0.27 |
| 2013 | 0.26 | 1.29 | -13.18 | 1.29 | -13.18 | 0.33 | -1.13 |
| 2014 | 0.32 | 0.70 | -11.06 | 0.70 | -11.06 | -1.38 | -2.44 |
| 2015 | -0.01 | 0.09 | -11.30 | 0.09 | -11.30 | -0.46 | -1.64 |
| 2016 | -0.08 | 0.75 | -11.04 | 0.75 | -11.04 | 0.24 | -1.25 |
| 2017 | 0.05 | 0.93 | -15.18 | 0.93 | -15.18 | 2.42 | 0.33 |
| 2018 | 0.29 | 2.31 | -11.36 | 2.31 | -11.36 | 0.51 | -1.12 |
| 2019 | 0.11 | 0.49 | -12.55 | 0.49 | -12.55 | -0.24 | -1.81 |
| 2020 | -0.01 | -0.59 | -8.45 | -0.59 | -8.45 | 1.69 | 0.86 |
| 2021 | 0.09 | 0.40 | -7.69 | 0.40 | -7.69 | -0.05 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -2% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 0.93% against 0.89%).
- Against the market: long side 0.16% a year (Sharpe 0.08), short side 0.73% (Sharpe 0.39; positive = its names lagged the market); long share 18%. Raw: long 8.05%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 64% | 0.57% | 0.60 | 0.34 |
| high | 36% | 0.32% | 0.26 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.050% | 5.6% | 577 |
| MSTR@2004-01-02 | MSTR | 0.046% | 5.2% | 477 |
| MTDR@2012-02-02 | MTDR | -0.046% | -5.2% | 1342 |
| TRGP@2010-12-07 | TRGP | -0.045% | -5.0% | 1912 |
| NBIX@2004-01-02 | NBIX | -0.043% | -4.9% | 1739 |
| PLCE@2004-01-02 | PLCE | 0.039% | 4.4% | 1736 |
| RARE@2014-01-31 | RARE | -0.039% | -4.4% | 1029 |
| JWN@2004-01-02 | JWN | -0.038% | -4.3% | 2517 |
| SPR@2006-11-21 | SPR | -0.038% | -4.3% | 2493 |
| TEX@2004-01-02 | TEX | 0.038% | 4.3% | 1910 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00228 | 99.8% | 0.2273% | 2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00162 | 134.8% | -0.2178% | -2.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00193 | 108.0% | 0.2083% | 2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00171 | 98.0% | -0.1679% | -1.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00194 | -86.4% | 0.1677% | 1.9% | yes |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00272 | -57.8% | 0.1573% | 1.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00212 | 73.9% | 0.1569% | 1.8% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00223 | 69.2% | -0.1542% | -1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00158 | 97.6% | -0.1538% | -1.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00215 | 70.5% | -0.1514% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.16 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **30,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
