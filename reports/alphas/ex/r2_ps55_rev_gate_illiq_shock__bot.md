# r2_ps55_rev_gate_illiq_shock__bot

PS55 main within the less liquid half.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.01** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.49 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.11 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.97 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 17.4% |
| cost-model cost a year | 8.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 0.43% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.01 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.87 |
| residual Sharpe after momentum and reversal | 0.65 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.90 |
| rank IC x 100 | 0.06 | 0.12 |
| IC t-stat | 0.62 | 1.05 |
| P&L t-stat, gross, unsmoothed | 2.49 | 2.44 |
| Sharpe, gross, best-net half-life | 0.52 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.04 |
| best-net half-life | 20 | 20 |
| style R² | 0.55 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.01 | **0.65** | -0.00 | 0.71 | 0.67 |
| unsmoothed (h0) | 1.01 | 0.65 | -0.00 | 0.71 | 0.67 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.35 | 0.04 | -0.11 | 0.05 | 0.22 | -0.38 | -0.53 | -0.11 | -0.31 | 0.18 | 0.29 | 0.18 | 0.20 | -0.05 | 0.55 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.11 | 1.01 | -6.83% | 9.86% | 78.2% |
| 2 | -0.89 | 0.82 | -3.17% | 5.84% | 46.4% |
| 5 | -0.49 | 0.70 | -1.79% | 4.07% | 32.3% |
| 10 | -0.24 | 0.67 | -0.86% | 3.00% | 23.8% |
| 20 | -0.15 | 0.52 | -0.56% | 2.19% | 17.4% |
| 40 | -0.20 | 0.29 | -0.76% | 1.62% | 12.9% |
| 60 | -0.26 | 0.17 | -0.99% | 1.38% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.06 | -0.19 | -0.22 | -0.21 | -0.07 | -0.17 | -0.19 | -0.17 | 0.01 | 0.22 | 0.12 | 0.00 | -0.07 | -0.06 | -0.05 | -0.01 | 0.05 | -0.08 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 4.15 | -1.93 | 4.15 | -1.93 | 2.00 | 0.97 |
| 2013 | 0.05 | 1.50 | -5.31 | 1.50 | -5.31 | -0.96 | -2.23 |
| 2014 | 0.10 | 0.20 | -4.56 | 0.20 | -4.56 | -0.11 | -0.94 |
| 2015 | 0.18 | 0.97 | -3.21 | 0.97 | -3.21 | -0.78 | -1.45 |
| 2016 | -0.46 | -0.35 | -4.77 | -0.35 | -4.77 | 0.64 | -0.22 |
| 2017 | 0.18 | 0.75 | -3.81 | 0.75 | -3.81 | 0.78 | -0.18 |
| 2018 | 0.30 | 2.06 | -2.83 | 2.06 | -2.83 | 0.03 | -0.93 |
| 2019 | -0.56 | -0.81 | -5.63 | -0.81 | -5.63 | 1.45 | 0.55 |
| 2020 | 0.51 | 2.21 | 0.84 | 2.21 | 0.84 | 1.01 | 0.69 |
| 2021 | -0.21 | 0.22 | -2.57 | 0.22 | -2.57 | 0.90 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.01

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 3.24% against 3.27%).
- Against the market: long side 2.00% a year (Sharpe 0.78), short side 1.28% (Sharpe 0.56; positive = its names lagged the market); long share 61%. Raw: long 9.88%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 2.00% | 0.90 | 0.67 |
| mid | 39% | 1.27% | 0.82 | 0.33 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KOP@2006-02-01 | KOP | 0.049% | 1.5% | 2517 |
| INSM@2004-01-02 | INSM | 0.048% | 1.5% | 1987 |
| WATT@2014-03-28 | WATT | 0.046% | 1.4% | 595 |
| GCO@2004-01-02 | GCO | 0.046% | 1.4% | 2249 |
| XONE@2013-02-07 |  | -0.045% | -1.4% | 1114 |
| MXWL@2004-01-02 | MXWL | -0.044% | -1.3% | 901 |
| BAS@2005-12-09 | BAS | 0.044% | 1.3% | 1042 |
| HOLI@2008-08-01 | HOLI | 0.043% | 1.3% | 2390 |
| COKE@2004-01-02 | COKE | -0.042% | -1.3% | 2517 |
| SPPI@2004-01-02 | SPPI | 0.042% | 1.3% | 1322 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00176 | 171.6% | 0.3013% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00130 | 230.9% | -0.3012% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00162 | 172.2% | 0.2796% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00183 | 145.0% | 0.2654% | 0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00151 | 168.1% | 0.2530% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00197 | 121.7% | 0.2394% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00195 | 119.6% | 0.2329% | 0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00233 | 95.1% | -0.2213% | -0.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00221 | -87.3% | -0.1929% | -0.6% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00267 | -72.0% | -0.1919% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.11 | -1.10 |

## Trials

Trials in this window, every evaluation counted: **57,766**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
