# r2_fq29_cash_backing_3y__ctrl_sni

Control: net income over 12 quarters / average assets, annualised (the earnings half of the main score).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -180% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0053 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 4.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / -0.12% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | -0.04 |
| residual Sharpe after momentum and reversal | 0.38 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.09 |
| rank IC x 100 | 0.53 | 0.91 |
| IC t-stat | 4.13 | 4.20 |
| P&L t-stat, gross, unsmoothed | 0.58 | -0.12 |
| Sharpe, gross, best-net half-life | 0.20 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.54 | 0.83 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.38** | -0.18 | -0.03 | 0.10 |
| unsmoothed (h0) | 0.20 | 0.38 | -0.18 | -0.03 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.47 | 0.09 | 0.04 | -0.25 | -0.31 | 0.06 | -0.22 | 0.15 | 0.29 | 0.21 | 0.62 | 0.18 | -0.31 | 0.54 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.20 | -0.10% | 0.36% | 2.9% |
| 2 | -0.04 | 0.18 | -0.10% | 0.30% | 2.4% |
| 5 | -0.06 | 0.15 | -0.15% | 0.28% | 2.2% |
| 10 | -0.07 | 0.14 | -0.18% | 0.27% | 2.2% |
| 20 | -0.09 | 0.12 | -0.22% | 0.27% | 2.1% |
| 40 | -0.10 | 0.11 | -0.24% | 0.27% | 2.1% |
| 60 | -0.11 | 0.11 | -0.26% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.53 | 0.53 | 0.52 | 0.52 | 0.52 | 0.52 | 0.52 | 0.52 | 0.52 | 0.51 | 0.51 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | -1.51 | -1.86 | -1.51 | -1.86 | -1.51 | -1.86 |
| 2013 | 0.25 | -1.28 | -1.66 | -1.28 | -1.66 | -1.28 | -1.66 |
| 2014 | 0.21 | -1.28 | -1.58 | -1.28 | -1.58 | -1.28 | -1.58 |
| 2015 | 0.48 | 0.74 | 0.48 | 0.74 | 0.48 | 0.74 | 0.48 |
| 2016 | 0.86 | 2.12 | 1.88 | 2.12 | 1.88 | 2.12 | 1.88 |
| 2017 | 0.71 | -0.35 | -0.65 | -0.35 | -0.65 | -0.35 | -0.65 |
| 2018 | 0.62 | 0.58 | 0.32 | 0.58 | 0.32 | 0.58 | 0.32 |
| 2019 | 0.33 | -0.33 | -0.60 | -0.33 | -0.60 | -0.33 | -0.60 |
| 2020 | -0.00 | -0.58 | -0.76 | -0.58 | -0.76 | -0.58 | -0.76 |
| 2021 | 1.63 | 2.15 | 1.96 | 2.15 | 1.96 | 2.15 | 1.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: -180% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.83% against 0.52%).
- Against the market: long side 0.60% a year (Sharpe 0.44), short side -0.12% (Sharpe -0.05; positive = its names lagged the market); long share 124%. Raw: long 8.48%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 163% | 0.84% | 0.72 | 0.31 |
| mid | -65% | -0.34% | -0.28 | 0.34 |
| high | 3% | 0.01% | 0.02 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.095% | -18.3% | 2426 |
| STMP@2004-01-02 |  | 0.076% | 14.7% | 2385 |
| UBNT@2011-10-14 | UI | 0.064% | 12.4% | 2307 |
| DXCM@2005-04-14 | DXCM | -0.058% | -11.1% | 2432 |
| MED@2004-01-02 | MED | 0.056% | 10.7% | 2426 |
| MANH@2004-01-02 | MANH | 0.054% | 10.4% | 2430 |
| AVII@2004-01-02 | SRPT | -0.053% | -10.1% | 2328 |
| AMZN@2004-01-02 | AMZN | -0.051% | -9.8% | 2517 |
| ALGN@2004-01-02 | ALGN | 0.050% | 9.7% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.049% | -9.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00216 | 146.0% | 0.3158% | 6.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00109 | 281.1% | -0.3071% | -5.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00158 | 168.1% | -0.2661% | -5.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00094 | 199.7% | -0.1872% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1788% | -3.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00174 | 97.6% | -0.1697% | -3.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00179 | 91.1% | 0.1635% | 3.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1456% | -2.8% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00207 | -68.0% | -0.1407% | -2.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1390% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.28 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **37,480**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
