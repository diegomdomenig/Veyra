# r2_fq46_intangible_adj_bp__gwp

Goodwill yield, negative: ind(-goodwill / market cap).

Family FU-Q, catalogue idea FQ46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.51 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.33 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / -0.25% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.17 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.40 | 0.08 |
| residual Sharpe after momentum and reversal | 0.45 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.11 |
| rank IC x 100 | 0.33 | 0.15 |
| IC t-stat | 2.73 | 1.05 |
| P&L t-stat, gross, unsmoothed | 1.22 | 0.25 |
| Sharpe, gross, best-net half-life | 0.54 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.54 | **0.45** | 0.32 | -0.04 | 0.41 |
| unsmoothed (h0) | 0.40 | 0.35 | 0.36 | -0.10 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.12 | 0.37 | 0.05 | -0.05 | 0.11 | 0.59 | 0.06 | 0.50 | 0.01 | -0.39 | -0.48 | -0.45 | -0.53 | 0.36 | 0.71 | 0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.40 | 0.38% | 0.34% | 2.7% |
| 2 | 0.21 | 0.42 | 0.52% | 0.27% | 2.1% |
| 5 | 0.24 | 0.44 | 0.58% | 0.25% | 2.0% |
| 10 | 0.26 | 0.46 | 0.63% | 0.24% | 1.9% |
| 20 | 0.29 | 0.49 | 0.69% | 0.24% | 1.9% |
| 40 | 0.32 | 0.52 | 0.74% | 0.23% | 1.9% |
| 60 | 0.33 | 0.54 | 0.76% | 0.23% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.33 | 0.32 | 0.33 | 0.33 | 0.32 | 0.33 | 0.32 | 0.32 | 0.31 | 0.31 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | -0.90 | -1.25 | -1.13 | -1.55 | -0.90 | -1.25 |
| 2013 | -0.28 | -0.44 | -0.86 | -0.47 | -0.97 | -0.44 | -0.86 |
| 2014 | 0.08 | -0.42 | -0.77 | -0.43 | -0.84 | -0.42 | -0.77 |
| 2015 | 0.64 | 0.97 | 0.71 | 0.99 | 0.70 | 0.97 | 0.71 |
| 2016 | -0.39 | -1.35 | -1.59 | -1.48 | -1.76 | -1.35 | -1.59 |
| 2017 | 0.62 | 1.95 | 1.67 | 1.75 | 1.43 | 1.95 | 1.67 |
| 2018 | 1.32 | 2.72 | 2.49 | 2.72 | 2.45 | 2.72 | 2.49 |
| 2019 | 0.08 | -0.52 | -0.73 | -0.66 | -0.90 | -0.52 | -0.73 |
| 2020 | 0.99 | 1.83 | 1.69 | 1.42 | 1.26 | 1.83 | 1.69 |
| 2021 | 0.35 | -0.08 | -0.25 | -0.22 | -0.42 | -0.08 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.54

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.16% against 1.24%).
- Against the market: long side 1.48% a year (Sharpe 1.39), short side -0.25% (Sharpe -0.16; positive = its names lagged the market); long share 120%. Raw: long 9.35%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.28% | 0.31 | 0.34 |
| mid | 31% | 0.39% | 0.41 | 0.33 |
| high | 46% | 0.57% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.048% | 3.9% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.045% | 3.7% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.040% | -3.2% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.040% | 3.2% | 2517 |
| HCA@2011-03-10 | HCA | 0.034% | 2.8% | 2476 |
| ASF@2004-01-02 | NSP | 0.034% | 2.8% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.034% | 2.8% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.034% | 2.7% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.033% | -2.7% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.033% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00164 | 95.2% | -0.1561% | -1.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00149 | 81.4% | -0.1209% | -1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00102 | 114.4% | -0.1171% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00073 | 151.2% | 0.1108% | 0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00034 | 281.1% | 0.0950% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00040 | 230.9% | 0.0933% | 0.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00107 | -87.3% | 0.0931% | 0.8% | yes |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00127 | -72.3% | 0.0916% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00054 | 168.1% | 0.0912% | 0.7% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00145 | 61.9% | -0.0901% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: -9% of the gross P&L (11% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.87% against 0.98%).
- Against the market: long side 1.49% a year (Sharpe 1.36), short side -0.51% (Sharpe -0.30; positive = its names lagged the market); long share 152%. Raw: long 9.37%, short -8.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.22% | 0.23 | 0.34 |
| mid | 26% | 0.25% | 0.24 | 0.33 |
| high | 51% | 0.50% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.049% | 5.0% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.046% | 4.7% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.039% | 4.0% | 2516 |
| SGMS@2004-01-02 | SGMS | -0.038% | -3.9% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.034% | 3.5% | 2516 |
| HCA@2011-03-10 | HCA | 0.034% | 3.5% | 2476 |
| ASF@2004-01-02 | NSP | 0.034% | 3.5% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.033% | 3.4% | 2517 |
| STRP@2013-08-01 |  | 0.033% | 3.3% | 565 |
| W@2014-10-02 | W | 0.032% | 3.3% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00129 | 95.2% | -0.1231% | -1.3% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00146 | 81.4% | -0.1188% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00104 | 114.4% | -0.1188% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00077 | 151.2% | 0.1171% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00063 | 168.1% | 0.1058% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00037 | 281.1% | 0.1047% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00044 | 230.9% | 0.1021% | 1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00107 | -87.3% | 0.0935% | 1.0% | yes |
| 2017-08-10 | BW@2015-07-01 | BW | -0.00125 | -72.3% | 0.0903% | 0.9% |  |
| 2014-05-15 | GTIV@2004-01-02 | GTIV | -0.00144 | 61.9% | -0.0894% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.38 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **49,478**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
