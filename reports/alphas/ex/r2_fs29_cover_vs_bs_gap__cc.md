# r2_fs29_cover_vs_bs_gap__cc

Comparison: -ln(cover count / previous filing's cover count), the whole quarter's change the filing reveals, held 42 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 15% / 73% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / -1.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.07 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.13 | 0.04 |
| residual Sharpe after momentum and reversal | 0.48 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.14 |
| rank IC x 100 | -0.01 | 0.08 |
| IC t-stat | -0.15 | 0.90 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.11 |
| Sharpe, gross, best-net half-life | 0.02 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.09 |
| best-net half-life | 40 | 60 |
| style R² | 0.66 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.13 | **0.48** | -0.39 | -0.04 | 0.34 |
| unsmoothed (h0) | 0.13 | 0.48 | -0.39 | -0.04 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.05 | -0.39 | 0.01 | 0.02 | -0.18 | -0.60 | 0.05 | -0.47 | 0.04 | 0.40 | 0.42 | 0.49 | 0.40 | -0.40 | 0.66 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.13 | -1.82% | 1.97% | 15.6% |
| 2 | -0.41 | 0.11 | -1.19% | 1.24% | 9.9% |
| 5 | -0.30 | 0.09 | -0.83% | 0.83% | 6.6% |
| 10 | -0.25 | 0.04 | -0.70% | 0.58% | 4.6% |
| 20 | -0.22 | 0.02 | -0.63% | 0.44% | 3.5% |
| 40 | -0.19 | 0.02 | -0.56% | 0.37% | 2.9% |
| 60 | -0.19 | 0.00 | -0.59% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.03 | -0.03 | -0.05 | -0.05 | -0.04 | -0.04 | -0.06 | -0.06 | -0.07 | -0.08 | -0.08 | -0.07 | -0.05 | -0.04 | -0.04 | -0.03 | -0.04 | -0.03 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.75 | -0.19 | 0.75 | -0.19 | 0.95 | 0.62 |
| 2013 | 0.02 | 0.88 | -0.25 | 0.88 | -0.25 | 1.13 | 0.77 |
| 2014 | -0.06 | -0.24 | -1.13 | -0.24 | -1.13 | -0.96 | -1.25 |
| 2015 | -0.35 | -0.37 | -1.12 | -0.37 | -1.12 | -0.72 | -0.93 |
| 2016 | 0.22 | 2.23 | 1.38 | 2.23 | 1.38 | 2.01 | 1.79 |
| 2017 | -0.05 | 0.50 | -0.55 | 0.50 | -0.55 | -0.53 | -0.80 |
| 2018 | -0.04 | -0.05 | -0.85 | -0.05 | -0.85 | -0.53 | -0.77 |
| 2019 | 0.14 | -0.22 | -0.94 | -0.22 | -0.94 | 0.36 | 0.16 |
| 2020 | -0.73 | -1.47 | -1.96 | -1.47 | -1.96 | -1.65 | -1.79 |
| 2021 | 0.52 | 0.90 | 0.32 | 0.90 | 0.32 | 1.34 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.13

- Top 1% of name-days: 63% of the gross P&L (15% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.59% against 0.39%).
- Against the market: long side 1.09% a year (Sharpe 0.56), short side -0.73% (Sharpe -0.31; positive = its names lagged the market); long share 307%. Raw: long 8.96%, short -8.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 0.51% | 0.37 | 0.33 |
| mid | 42% | 0.17% | 0.09 | 0.35 |
| high | -70% | -0.28% | -0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DBRN@2004-01-02 | ASNA | 0.131% | 33.2% | 854 |
| FLEX@2004-01-02 | FLEX | 0.112% | 28.4% | 1601 |
| BLI@2004-01-02 | BIG | 0.107% | 27.1% | 1680 |
| RH@2012-11-02 | RH | 0.107% | 27.0% | 1310 |
| PLCE@2004-01-02 | PLCE | 0.102% | 25.7% | 1607 |
| GME@2004-01-02 | GME | -0.090% | -22.9% | 1403 |
| TSLA@2010-06-29 | TSLA | -0.090% | -22.9% | 1691 |
| CREE@2004-01-02 | WOLF | -0.090% | -22.9% | 1125 |
| URI@2004-01-02 | URI | 0.078% | 19.9% | 1554 |
| WDC@2004-01-02 | WDC | -0.077% | -19.4% | 1592 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.01628 | 40.2% | -0.6547% | -16.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00312 | 199.7% | 0.6239% | 15.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00429 | 134.8% | -0.5783% | -14.7% |  |
| 2014-01-16 | BBY@2004-01-02 | BBY | -0.01788 | -28.6% | 0.5111% | 13.0% |  |
| 2015-10-14 | BOFI@2005-03-15 | BOFI | -0.01673 | -30.2% | 0.5049% | 12.8% |  |
| 2016-01-29 | COHR@2004-01-02 | COHR | 0.01960 | 23.6% | 0.4616% | 11.7% |  |
| 2013-01-31 | LQDT@2006-02-23 | LQDT | -0.01966 | -22.4% | 0.4404% | 11.2% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.01018 | 42.6% | -0.4335% | -11.0% |  |
| 2018-02-01 | GES@2004-01-02 | GES | 0.02420 | -17.7% | -0.4294% | -10.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00443 | 92.7% | -0.4106% | -10.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | -0.12 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **10,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
