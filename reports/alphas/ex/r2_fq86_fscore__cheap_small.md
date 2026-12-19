# r2_fq86_fscore__cheap_small

The F-score among the cheapest third by IBE / market cap outside the 1,000 largest names (where the paper found it).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.07 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -584% / 11% / 182% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.12 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 3.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -2.28 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 9.1% |
| cost-model cost a year | 7.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / -0.70% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.01 |
| residual Sharpe after momentum and reversal | -0.07 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.14 |
| rank IC x 100 | 0.18 | 0.22 |
| IC t-stat | 3.12 | 3.35 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.04 |
| Sharpe, gross, best-net half-life | 0.11 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.31 |
| best-net half-life | 0 | 0 |
| style R² | 0.26 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **-0.07** | 0.16 | 0.10 | 0.06 |
| unsmoothed (h0) | 0.11 | -0.07 | 0.16 | 0.10 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | -0.19 | -0.04 | 0.04 | -0.11 | 0.19 | -0.12 | 0.02 | 0.16 | 0.03 | 0.05 | 0.36 | 0.05 | 0.01 | 0.26 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.11 | -1.03% | 1.14% | 9.1% |
| 2 | -0.35 | -0.07 | -1.15% | 0.68% | 5.4% |
| 5 | -0.39 | -0.14 | -1.28% | 0.56% | 4.4% |
| 10 | -0.40 | -0.17 | -1.29% | 0.49% | 3.9% |
| 20 | -0.39 | -0.18 | -1.26% | 0.44% | 3.5% |
| 40 | -0.40 | -0.19 | -1.26% | 0.40% | 3.2% |
| 60 | -0.42 | -0.21 | -1.31% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.14 | 0.13 | 0.13 | 0.13 | 0.14 | 0.14 | 0.12 | 0.12 | 0.12 | 0.11 | 0.14 | 0.12 | 0.11 | 0.12 | 0.12 | 0.10 | 0.11 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -1.34 | -1.89 | -1.34 | -1.89 | -1.34 | -1.89 |
| 2013 | 0.25 | 0.92 | 0.34 | 0.92 | 0.34 | 0.92 | 0.34 |
| 2014 | 0.45 | 2.43 | 1.91 | 2.43 | 1.91 | 2.43 | 1.91 |
| 2015 | 0.27 | 0.22 | -0.18 | 0.22 | -0.18 | 0.22 | -0.18 |
| 2016 | 0.15 | -0.16 | -0.63 | -0.16 | -0.63 | -0.16 | -0.63 |
| 2017 | 0.15 | 0.36 | -0.06 | 0.36 | -0.06 | 0.36 | -0.06 |
| 2018 | -0.06 | -0.45 | -0.86 | -0.45 | -0.86 | -0.45 | -0.86 |
| 2019 | -0.13 | -1.40 | -1.86 | -1.40 | -1.86 | -1.40 | -1.86 |
| 2020 | -0.25 | -1.20 | -1.48 | -1.20 | -1.48 | -1.20 | -1.48 |
| 2021 | 0.74 | 2.58 | 2.21 | 2.58 | 2.21 | 2.58 | 2.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -584% of the gross P&L (11% of the absolute contributions); top 10 names: 182%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.67% against 0.36%).
- Against the market: long side 1.06% a year (Sharpe 0.26), short side -0.70% (Sharpe -0.17; positive = its names lagged the market); long share 296%. Raw: long 8.95%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 219% | 0.80% | 0.30 | 0.69 |
| mid | -81% | -0.30% | -0.15 | 0.28 |
| high | -38% | -0.14% | -0.16 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.195% | 53.6% | 1689 |
| BWS@2004-01-02 | CAL | 0.159% | 43.6% | 2176 |
| TROX@2012-06-18 | TROX | 0.155% | 42.7% | 1253 |
| SYNA@2004-01-02 | SYNA | 0.144% | 39.6% | 1846 |
| DCO@2004-01-02 | DCO | 0.136% | 37.2% | 696 |
| REGI@2012-01-19 | REGI | 0.131% | 36.1% | 2092 |
| CONN@2004-01-02 | CONN | -0.129% | -35.3% | 1666 |
| LCI@2004-01-02 | LCI | -0.125% | -34.4% | 1011 |
| FOSL@2004-01-02 | FOSL | -0.121% | -33.2% | 1061 |
| KEM@2010-06-22 |  | 0.117% | 32.1% | 896 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00618 | 171.6% | -1.0602% | -29.1% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00771 | 91.1% | 0.7020% | 19.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00478 | 119.6% | -0.5714% | -15.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00584 | 92.8% | -0.5421% | -14.9% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00579 | 80.4% | -0.4655% | -12.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00369 | 121.7% | -0.4487% | -12.3% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00752 | 58.5% | 0.4398% | 12.1% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00725 | 60.6% | 0.4396% | 12.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00450 | 97.6% | -0.4392% | -12.1% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | 0.00725 | -60.4% | -0.4376% | -12.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.26 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **82,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
