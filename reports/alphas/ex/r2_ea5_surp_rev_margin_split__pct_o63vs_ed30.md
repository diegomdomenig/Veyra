# r2_ea5_surp_rev_margin_split__pct_o63vs_ed30

EA5 DIAGNOSTIC (decision 2, not tradable: the edit lag is known only today): __pct_o63vs on records last edited within 30 days of the release.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 12% / 22% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.72 |
| IC t-stat (Newey-West, 10 lags) | 4.70 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0059 / 5.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.57 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.76 | 0.56 |
| residual Sharpe after momentum and reversal | 0.65 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.59 |
| rank IC x 100 | 0.37 | 0.41 |
| IC t-stat | 4.70 | 4.90 |
| P&L t-stat, gross, unsmoothed | 2.23 | 1.69 |
| Sharpe, gross, best-net half-life | 0.70 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.65** | 0.20 | 0.01 | 0.38 |
| unsmoothed (h0) | 0.76 | 0.65 | 0.20 | 0.01 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.19 | 0.05 | -0.03 | 0.06 | 0.63 | -0.04 | 0.37 | 0.09 | -0.37 | -0.32 | -0.28 | -0.28 | 0.34 | 0.50 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.76 | 0.15% | 0.74% | 5.9% |
| 2 | 0.14 | 0.65 | 0.20% | 0.53% | 4.2% |
| 5 | 0.15 | 0.60 | 0.22% | 0.46% | 3.6% |
| 10 | 0.17 | 0.57 | 0.26% | 0.42% | 3.3% |
| 20 | 0.23 | 0.60 | 0.38% | 0.38% | 3.0% |
| 40 | 0.33 | 0.65 | 0.55% | 0.34% | 2.7% |
| 60 | 0.39 | 0.70 | 0.68% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.36 | 0.34 | 0.34 | 0.32 | 0.32 | 0.32 | 0.31 | 0.31 | 0.30 | 0.31 | 0.33 | 0.31 | 0.31 | 0.31 | 0.31 | 0.31 | 0.32 | 0.33 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.09 | 0.99 | 0.54 | 0.99 | 0.54 | 0.83 | 0.56 |
| 2014 | 0.11 | 0.92 | -0.00 | 0.92 | -0.00 | 1.86 | 1.44 |
| 2015 | 0.68 | 1.40 | 0.68 | 1.40 | 0.68 | 1.53 | 1.18 |
| 2016 | 0.12 | -1.41 | -2.25 | -1.41 | -2.25 | -2.07 | -2.43 |
| 2017 | 0.61 | 1.97 | 1.11 | 1.97 | 1.11 | 2.32 | 1.92 |
| 2018 | 0.53 | 1.55 | 0.76 | 1.55 | 0.76 | 1.07 | 0.69 |
| 2019 | 0.01 | -0.56 | -1.29 | -0.56 | -1.29 | -0.95 | -1.31 |
| 2020 | 0.41 | 0.79 | 0.28 | 0.79 | 0.28 | 0.73 | 0.50 |
| 2021 | 0.62 | 1.67 | 0.94 | 1.67 | 0.94 | 1.76 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: -37% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.15% against 1.10%).
- Against the market: long side 0.84% a year (Sharpe 0.46), short side 0.23% (Sharpe 0.12; positive = its names lagged the market); long share 78%. Raw: long 6.79%, short -5.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.39% | 0.57 | 0.26 |
| mid | 10% | 0.11% | 0.14 | 0.29 |
| high | 54% | 0.59% | 0.75 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACO@2004-01-02 | ACO | 0.054% | 4.9% | 63 |
| IGTE@2004-01-02 |  | 0.050% | 4.6% | 492 |
| TTEC@2004-01-02 | TTEC | 0.040% | 3.7% | 1891 |
| HSP@2004-05-03 |  | 0.039% | 3.6% | 464 |
| CNI@2004-01-02 | CNI | -0.038% | -3.4% | 1840 |
| AZZ@2004-01-02 | AZZ | -0.037% | -3.3% | 1655 |
| STMP@2004-01-02 |  | 0.037% | 3.3% | 1794 |
| GDOT@2010-07-22 | GDOT | 0.034% | 3.1% | 2039 |
| WIRE@2004-01-02 | WIRE | 0.032% | 2.9% | 1895 |
| VEEV@2013-10-16 | VEEV | 0.032% | 2.9% | 1693 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-02 | CNI@2004-01-02 | CNI | 0.00924 | -48.6% | -0.4495% | -4.1% |  |
| 2013-09-09 | MOLX@2004-01-02 | MOLX | -0.00994 | 31.7% | -0.3147% | -2.9% |  |
| 2013-07-26 | CAM@2004-01-02 | CAM | -0.06350 | -4.7% | 0.2985% | 2.7% |  |
| 2014-02-12 | ACO@2004-01-02 | ACO | 0.02275 | 12.3% | 0.2801% | 2.6% |  |
| 2013-07-30 | POT@2004-01-02 | POT | -0.01665 | -16.5% | 0.2755% | 2.5% |  |
| 2013-07-22 | IGTE@2004-01-02 | IGTE | 0.05862 | 3.8% | 0.2199% | 2.0% |  |
| 2013-08-20 | BOBE@2004-01-02 | BOBE | 0.02009 | 10.3% | 0.2074% | 1.9% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | 0.00569 | 35.2% | 0.2004% | 1.8% |  |
| 2014-01-13 | FO@2004-01-02 | BEAM | -0.00757 | 24.6% | -0.1859% | -1.7% |  |
| 2014-11-03 | SAPE@2004-01-02 | SAPE | 0.00385 | 42.0% | 0.1619% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.29 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **40,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
