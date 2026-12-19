# r2_an35_pt_breadth__xown_w63

As xown over 63 sessions (breadth window and own return).

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.69 / 0.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 22% / 13% / 13% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.36 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.68 | 0.61 |
| residual Sharpe after momentum and reversal | 0.33 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.64 |
| rank IC x 100 | 0.29 | 0.42 |
| IC t-stat | 3.36 | 3.95 |
| P&L t-stat, gross, unsmoothed | 2.25 | 1.92 |
| Sharpe, gross, best-net half-life | 0.54 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.68 | **0.33** | 0.30 | 0.15 | 0.45 |
| unsmoothed (h0) | 0.68 | 0.33 | 0.30 | 0.15 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.05 | 0.13 | 0.03 | -0.00 | -0.03 | 0.63 | -0.13 | 0.36 | 0.06 | -0.37 | -0.24 | -0.23 | -0.19 | 0.29 | 0.49 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.68 | -0.12% | 1.32% | 10.5% |
| 2 | 0.06 | 0.55 | 0.12% | 0.79% | 6.3% |
| 5 | 0.07 | 0.50 | 0.15% | 0.64% | 5.1% |
| 10 | 0.07 | 0.46 | 0.15% | 0.55% | 4.3% |
| 20 | 0.11 | 0.45 | 0.22% | 0.46% | 3.7% |
| 40 | 0.21 | 0.51 | 0.44% | 0.39% | 3.1% |
| 60 | 0.26 | 0.54 | 0.57% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.29 | 0.28 | 0.29 | 0.28 | 0.27 | 0.26 | 0.23 | 0.23 | 0.23 | 0.22 | 0.23 | 0.22 | 0.23 | 0.24 | 0.25 | 0.22 | 0.21 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 0.96 | -0.14 | 0.96 | -0.14 | -0.00 | -0.34 |
| 2013 | 0.82 | 2.13 | 0.89 | 2.13 | 0.89 | 1.26 | 0.81 |
| 2014 | 0.09 | 0.40 | -0.67 | 0.40 | -0.67 | 1.51 | 1.03 |
| 2015 | 0.03 | 0.85 | -0.05 | 0.85 | -0.05 | 0.85 | 0.42 |
| 2016 | 0.00 | -0.77 | -1.62 | -0.77 | -1.62 | -0.19 | -0.57 |
| 2017 | -0.57 | 0.50 | -0.24 | 0.50 | -0.24 | 0.26 | -0.09 |
| 2018 | 0.33 | 0.88 | 0.17 | 0.88 | 0.17 | 0.53 | 0.26 |
| 2019 | 0.25 | -0.58 | -1.28 | -0.58 | -1.28 | -0.86 | -1.13 |
| 2020 | 0.76 | 1.30 | 0.77 | 1.30 | 0.77 | 0.72 | 0.53 |
| 2021 | 0.89 | 1.16 | 0.62 | 1.16 | 0.62 | 1.66 | 1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.68

- Top 1% of name-days: 22% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.45% against 1.45%).
- Against the market: long side 0.76% a year (Sharpe 0.48), short side 0.69% (Sharpe 0.49; positive = its names lagged the market); long share 53%. Raw: long 8.63%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.33% | 0.41 | 0.18 |
| mid | 21% | 0.31% | 0.31 | 0.32 |
| high | 56% | 0.82% | 0.49 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.066% | -4.5% | 571 |
| NFLX@2004-01-02 | NFLX | 0.057% | 3.9% | 2517 |
| AMD@2004-01-02 | AMD | 0.056% | 3.9% | 1532 |
| NVDA@2004-01-02 | NVDA | 0.054% | 3.7% | 2517 |
| CWEI@2004-01-02 | CWEI | -0.050% | -3.4% | 1055 |
| FL@2004-01-02 | FL | 0.048% | 3.3% | 2418 |
| TRGP@2010-12-07 | TRGP | 0.047% | 3.3% | 2408 |
| NVAX@2004-01-02 | NVAX | -0.046% | -3.2% | 753 |
| VSI@2009-10-28 | VSI | 0.044% | 3.0% | 1298 |
| BRKS@2004-01-02 | AZTA | 0.042% | 2.9% | 1700 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00151 | 199.7% | -0.3011% | -2.1% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00568 | 52.5% | -0.2981% | -2.1% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.00752 | -36.5% | 0.2741% | 1.9% |  |
| 2017-08-04 | AAOI@2013-09-26 | AAOI | 0.00789 | -34.1% | -0.2689% | -1.9% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00678 | -35.5% | 0.2408% | 1.7% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.00478 | 47.2% | -0.2253% | -1.6% |  |
| 2017-08-28 | KITE@2014-06-20 | KITE | 0.00796 | 28.0% | 0.2229% | 1.5% |  |
| 2017-08-18 | FL@2004-01-02 | FL | -0.00750 | -27.9% | 0.2094% | 1.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00290 | 71.9% | -0.2087% | -1.4% |  |
| 2017-06-08 | NLNK@2011-11-11 | NLNK | 0.00472 | -41.2% | -0.1945% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.23 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **92,703**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
