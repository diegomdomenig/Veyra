# r2_fq29_cash_backing_3y__wc

Accruals other than D&A over 12 quarters: (CFO - D&A - net income) / average assets, annualised (the main score less its investment part).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.58 / 0.58 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 12% / 27% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.64 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.55 |
| residual Sharpe after momentum and reversal | 0.64 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.41 |
| rank IC x 100 | 0.06 | -0.10 |
| IC t-stat | 0.64 | -0.85 |
| P&L t-stat, gross, unsmoothed | 2.13 | 1.74 |
| Sharpe, gross, best-net half-life | 0.67 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.33 |
| best-net half-life | 60 | 0 |
| style R² | 0.35 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.64** | 0.16 | -0.04 | 0.14 |
| unsmoothed (h0) | 0.67 | 0.64 | 0.16 | -0.04 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.04 | 0.25 | 0.01 | -0.01 | 0.12 | 0.31 | 0.03 | 0.21 | -0.04 | -0.29 | -0.33 | -0.46 | -0.30 | 0.26 | 0.35 | 0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.67 | 0.73% | 0.38% | 3.0% |
| 2 | 0.36 | 0.64 | 0.71% | 0.32% | 2.5% |
| 5 | 0.37 | 0.64 | 0.73% | 0.30% | 2.4% |
| 10 | 0.37 | 0.65 | 0.74% | 0.29% | 2.3% |
| 20 | 0.39 | 0.66 | 0.77% | 0.28% | 2.2% |
| 40 | 0.39 | 0.66 | 0.76% | 0.28% | 2.2% |
| 60 | 0.40 | 0.67 | 0.78% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 | 0.03 | 0.02 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -1.32 | -1.75 | -1.32 | -1.75 | -1.22 | -1.59 |
| 2013 | -0.30 | 0.07 | -0.35 | 0.07 | -0.35 | -0.12 | -0.47 |
| 2014 | 0.32 | 1.59 | 1.23 | 1.59 | 1.23 | 1.58 | 1.27 |
| 2015 | 0.42 | 1.55 | 1.21 | 1.55 | 1.21 | 1.83 | 1.53 |
| 2016 | -0.40 | -0.51 | -0.78 | -0.51 | -0.78 | -0.21 | -0.44 |
| 2017 | 0.28 | 1.29 | 0.97 | 1.29 | 0.97 | 1.26 | 0.99 |
| 2018 | 0.82 | 1.78 | 1.47 | 1.78 | 1.47 | 1.57 | 1.30 |
| 2019 | -0.32 | -0.19 | -0.50 | -0.19 | -0.50 | -0.25 | -0.52 |
| 2020 | 0.06 | 1.05 | 0.81 | 1.05 | 0.81 | 1.16 | 0.94 |
| 2021 | 0.05 | 1.07 | 0.74 | 1.07 | 0.74 | 0.75 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 85% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.12% against 1.35%).
- Against the market: long side 1.00% a year (Sharpe 0.56), short side 0.37% (Sharpe 0.29; positive = its names lagged the market); long share 73%. Raw: long 8.86%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.16% | -0.15 | 0.33 |
| mid | 66% | 0.89% | 0.83 | 0.34 |
| high | 46% | 0.62% | 0.70 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXCM@2005-04-14 | DXCM | 0.079% | 5.9% | 2432 |
| ZGNX@2010-11-23 | ZGNX | -0.074% | -5.5% | 1574 |
| ICPT@2012-10-11 | ICPT | 0.064% | 4.8% | 89 |
| FTNT@2009-11-18 | FTNT | 0.061% | 4.5% | 2429 |
| ADPT@2014-06-25 | ADPT | 0.060% | 4.5% | 442 |
| WFR@2004-01-02 | SUNE | 0.060% | 4.4% | 671 |
| PANW@2012-07-20 | PANW | 0.058% | 4.3% | 2120 |
| W@2014-10-02 | W | 0.057% | 4.2% | 1574 |
| TTD@2016-09-21 | TTD | -0.057% | -4.2% | 1070 |
| MPWR@2004-11-19 | MPWR | 0.056% | 4.2% | 2428 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00199 | 281.1% | 0.5598% | 4.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00226 | 199.7% | -0.4515% | -3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00259 | 172.2% | -0.4465% | -3.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00124 | 295.4% | 0.3661% | 2.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00171 | 168.1% | 0.2877% | 2.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00264 | 86.9% | -0.2295% | -1.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00234 | 97.6% | -0.2287% | -1.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00203 | 95.9% | -0.1949% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1844% | 1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00184 | 98.0% | 0.1806% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | 0.27 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **52,894**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
