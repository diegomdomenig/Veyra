# r2_fq29_cash_backing_3y__ctrl_prof

Control: plain profitability, net income over the last 4 quarters / average assets (ROA).

Family FU-Q, catalogue idea FQ29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -354% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0065 |
| IC information ratio, annualised | 1.76 |
| IC t-stat (Newey-West, 10 lags) | 5.03 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0065 / 5.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | -0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | -0.09 |
| residual Sharpe after momentum and reversal | 0.25 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.05 |
| rank IC x 100 | 0.65 | 0.98 |
| IC t-stat | 5.03 | 4.64 |
| P&L t-stat, gross, unsmoothed | 0.47 | -0.26 |
| Sharpe, gross, best-net half-life | 0.17 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.22 |
| best-net half-life | 0 | 0 |
| style R² | 0.49 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.25** | -0.06 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.17 | 0.25 | -0.06 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | -0.45 | 0.08 | 0.04 | -0.25 | -0.13 | 0.05 | -0.12 | 0.18 | 0.21 | 0.12 | 0.61 | 0.14 | -0.19 | 0.49 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.17 | -0.22% | 0.39% | 3.1% |
| 2 | -0.09 | 0.14 | -0.23% | 0.32% | 2.5% |
| 5 | -0.11 | 0.12 | -0.27% | 0.30% | 2.4% |
| 10 | -0.13 | 0.10 | -0.30% | 0.29% | 2.3% |
| 20 | -0.14 | 0.08 | -0.33% | 0.28% | 2.2% |
| 40 | -0.14 | 0.09 | -0.32% | 0.28% | 2.2% |
| 60 | -0.12 | 0.11 | -0.28% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.65 | 0.64 | 0.62 | 0.62 | 0.62 | 0.61 | 0.61 | 0.61 | 0.60 | 0.59 | 0.59 | 0.58 | 0.58 | 0.58 | 0.58 | 0.57 | 0.57 | 0.57 | 0.57 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | -0.92 | -1.27 | -0.92 | -1.27 | -0.92 | -1.27 |
| 2013 | 0.38 | -1.36 | -1.78 | -1.36 | -1.78 | -1.36 | -1.78 |
| 2014 | 0.49 | -0.84 | -1.15 | -0.84 | -1.15 | -0.84 | -1.15 |
| 2015 | 0.85 | 1.44 | 1.13 | 1.44 | 1.13 | 1.44 | 1.13 |
| 2016 | 0.81 | 1.63 | 1.35 | 1.63 | 1.35 | 1.63 | 1.35 |
| 2017 | 1.01 | -0.11 | -0.44 | -0.11 | -0.44 | -0.11 | -0.44 |
| 2018 | 0.38 | -0.18 | -0.47 | -0.18 | -0.47 | -0.18 | -0.47 |
| 2019 | 0.24 | -0.76 | -1.07 | -0.76 | -1.07 | -0.76 | -1.07 |
| 2020 | 0.06 | -0.76 | -0.97 | -0.76 | -0.97 | -0.76 | -0.97 |
| 2021 | 1.78 | 2.33 | 2.13 | 2.33 | 2.13 | 2.33 | 2.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: -354% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.77% against 0.42%).
- Against the market: long side 0.36% a year (Sharpe 0.24), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 94%. Raw: long 8.24%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 168% | 0.71% | 0.61 | 0.31 |
| mid | -31% | -0.13% | -0.11 | 0.34 |
| high | -37% | -0.15% | -0.16 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.081% | -19.1% | 2426 |
| STMP@2004-01-02 |  | 0.070% | 16.6% | 2385 |
| ADPT@2014-06-25 | ADPT | -0.069% | -16.4% | 442 |
| UBNT@2011-10-14 | UI | 0.065% | 15.4% | 2307 |
| MED@2004-01-02 | MED | 0.055% | 13.1% | 2426 |
| ALNY@2004-05-28 | ALNY | -0.053% | -12.6% | 2517 |
| MANH@2004-01-02 | MANH | 0.052% | 12.3% | 2430 |
| TTD@2016-09-21 | TTD | 0.050% | 12.0% | 1070 |
| AMZN@2004-01-02 | AMZN | -0.049% | -11.6% | 2517 |
| AVII@2004-01-02 | SRPT | -0.047% | -11.1% | 2122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2874% | -6.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00179 | 146.0% | 0.2613% | 6.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00137 | 168.1% | -0.2297% | -5.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00099 | 199.7% | -0.1969% | -4.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1794% | -4.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00193 | 91.1% | 0.1762% | 4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1725% | -4.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00248 | -68.0% | -0.1687% | -4.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00169 | 97.6% | -0.1650% | -3.9% |  |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00281 | -57.4% | -0.1612% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.88 | 0.46 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **51,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
