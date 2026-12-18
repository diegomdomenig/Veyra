# r2_ps55_rev_gate_illiq_shock__volume

-Z_3 (1 + 2 R(-av_5)): the volume part only.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.83 / 0.83 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.12 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.68 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.09 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 17.6% |
| cost-model cost a year | 5.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 0.83% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.09 | 0.85 |
| residual Sharpe after momentum and reversal | 0.83 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.87 |
| rank IC x 100 | 0.18 | 0.31 |
| IC t-stat | 1.23 | 1.62 |
| P&L t-stat, gross, unsmoothed | 2.68 | 2.44 |
| Sharpe, gross, best-net half-life | 0.59 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.09 | **0.83** | -0.02 | 0.70 | 0.73 |
| unsmoothed (h0) | 1.09 | 0.83 | -0.02 | 0.70 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.35 | 0.03 | -0.12 | 0.06 | 0.25 | -0.44 | -0.53 | -0.16 | -0.30 | 0.22 | 0.32 | 0.22 | 0.23 | -0.09 | 0.62 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.09 | 1.09 | -6.47% | 9.59% | 76.1% |
| 2 | -0.79 | 0.97 | -2.74% | 5.84% | 46.4% |
| 5 | -0.36 | 0.86 | -1.28% | 4.11% | 32.6% |
| 10 | -0.12 | 0.78 | -0.44% | 3.04% | 24.1% |
| 20 | -0.06 | 0.59 | -0.23% | 2.22% | 17.6% |
| 40 | -0.12 | 0.35 | -0.48% | 1.64% | 13.0% |
| 60 | -0.18 | 0.21 | -0.76% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.05 | -0.07 | -0.15 | -0.07 | 0.01 | -0.18 | -0.20 | -0.15 | 0.05 | 0.18 | 0.05 | -0.09 | -0.15 | -0.08 | 0.01 | -0.02 | 0.02 | -0.17 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.85 | 4.12 | -2.36 | 4.12 | -2.36 | 2.28 | 1.25 |
| 2013 | 0.35 | 2.93 | -5.03 | 2.93 | -5.03 | 0.41 | -0.86 |
| 2014 | -0.05 | -0.20 | -5.34 | -0.20 | -5.34 | -0.41 | -1.23 |
| 2015 | 0.33 | 1.02 | -3.26 | 1.02 | -3.26 | -1.13 | -1.77 |
| 2016 | -0.34 | 0.14 | -4.27 | 0.14 | -4.27 | 1.39 | 0.47 |
| 2017 | 0.34 | 1.47 | -4.16 | 1.47 | -4.16 | 0.53 | -0.50 |
| 2018 | 0.21 | 1.24 | -3.76 | 1.24 | -3.76 | 0.02 | -0.91 |
| 2019 | -0.56 | -0.68 | -5.52 | -0.68 | -5.52 | 2.02 | 1.08 |
| 2020 | 0.81 | 2.35 | 0.95 | 2.35 | 0.95 | 0.88 | 0.57 |
| 2021 | -0.17 | 0.31 | -2.26 | 0.31 | -2.26 | 1.00 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.09

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.33% against 3.37%).
- Against the market: long side 1.97% a year (Sharpe 1.08), short side 1.41% (Sharpe 0.98; positive = its names lagged the market); long share 58%. Raw: long 9.85%, short -6.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.06% | 0.85 | 0.33 |
| mid | 39% | 1.33% | 1.01 | 0.33 |
| high | 29% | 0.99% | 0.81 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.0% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.029% | 0.9% | 1740 |
| XONE@2013-02-07 |  | -0.029% | -0.9% | 1185 |
| BAS@2005-12-09 | BAS | 0.027% | 0.8% | 1383 |
| GCO@2004-01-02 | GCO | 0.026% | 0.8% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.026% | -0.8% | 901 |
| PBYI@2012-10-19 | PBYI | 0.026% | 0.8% | 1951 |
| LCI@2004-01-02 | LCI | 0.025% | 0.7% | 1639 |
| AEOS@2004-01-02 | AEO | 0.024% | 0.7% | 2517 |
| FB@2012-05-18 | FB | 0.023% | 0.7% | 2162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2518% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1958% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1472% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1449% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1342% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00093 | 130.0% | -0.1211% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1166% | 0.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00121 | 86.9% | 0.1055% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00078 | 124.5% | 0.0970% | 0.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00087 | 108.0% | -0.0942% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.20 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **56,800**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
