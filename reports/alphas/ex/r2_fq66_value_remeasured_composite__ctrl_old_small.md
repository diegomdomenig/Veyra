# r2_fq66_value_remeasured_composite__ctrl_old_small

Control: the rebuilt old composite (__ctrl_old) outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 1.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 6.7% |
| cost-model cost a year | 3.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / -0.35% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.18 |
| residual Sharpe after momentum and reversal | 0.39 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.28 |
| rank IC x 100 | 0.24 | 0.33 |
| IC t-stat | 1.94 | 2.38 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.52 |
| Sharpe, gross, best-net half-life | 0.21 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.00 |
| best-net half-life | 0 | 0 |
| style R² | 0.72 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.39** | -0.56 | 0.12 | 0.28 |
| unsmoothed (h0) | 0.21 | 0.39 | -0.56 | 0.12 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.09 | -0.41 | 0.01 | 0.04 | -0.15 | -0.48 | -0.08 | -0.39 | 0.09 | 0.40 | 0.50 | 0.68 | 0.45 | -0.34 | 0.72 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.02 | 0.21 | -0.09% | 0.84% | 6.7% |
| 2 | -0.04 | 0.11 | -0.19% | 0.50% | 3.9% |
| 5 | -0.09 | 0.05 | -0.44% | 0.42% | 3.3% |
| 10 | -0.14 | -0.01 | -0.68% | 0.38% | 3.0% |
| 20 | -0.18 | -0.06 | -0.88% | 0.36% | 2.8% |
| 40 | -0.22 | -0.09 | -1.01% | 0.35% | 2.7% |
| 60 | -0.23 | -0.10 | -1.08% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.22 | 0.21 | 0.22 | 0.21 | 0.22 | 0.22 | 0.20 | 0.21 | 0.19 | 0.18 | 0.19 | 0.19 | 0.17 | 0.16 | 0.15 | 0.13 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 1.90 | 1.44 | 1.90 | 1.44 | 1.90 | 1.44 |
| 2013 | 0.48 | 0.55 | 0.14 | 0.55 | 0.14 | 0.55 | 0.14 |
| 2014 | 0.37 | 0.10 | -0.20 | 0.10 | -0.20 | 0.10 | -0.20 |
| 2015 | 0.09 | -0.42 | -0.63 | -0.42 | -0.63 | -0.42 | -0.63 |
| 2016 | 0.99 | 1.98 | 1.75 | 1.98 | 1.75 | 1.98 | 1.75 |
| 2017 | -0.10 | -1.56 | -1.82 | -1.56 | -1.82 | -1.56 | -1.82 |
| 2018 | -0.20 | -0.80 | -1.05 | -0.80 | -1.05 | -0.80 | -1.05 |
| 2019 | -0.21 | -0.11 | -0.32 | -0.11 | -0.32 | -0.11 | -0.32 |
| 2020 | -0.62 | -0.71 | -0.87 | -0.71 | -0.87 | -0.71 | -0.87 |
| 2021 | 1.05 | 2.24 | 2.04 | 2.24 | 2.04 | 2.24 | 2.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -27% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 1.39% against 1.00%).
- Against the market: long side 1.35% a year (Sharpe 0.38), short side -0.35% (Sharpe -0.10; positive = its names lagged the market); long share 135%. Raw: long 9.23%, short -8.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | 1.30% | 0.45 | 0.63 |
| mid | -27% | -0.27% | -0.12 | 0.34 |
| high | -2% | -0.02% | -0.03 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.087% | -8.7% | 1592 |
| STRP@2013-08-01 |  | -0.083% | -8.3% | 562 |
| AVII@2004-01-02 | SRPT | -0.080% | -8.0% | 1221 |
| SEM@2009-09-25 | SEM | 0.080% | 7.9% | 2179 |
| HEES@2006-01-31 | HEES | 0.072% | 7.2% | 2412 |
| SANM@2004-01-02 | SANM | 0.072% | 7.1% | 2090 |
| USNA@2004-01-02 | USNA | 0.072% | 7.1% | 2431 |
| KRA@2009-12-17 | KRA | 0.071% | 7.1% | 2476 |
| ICPT@2012-10-11 | ICPT | -0.071% | -7.1% | 891 |
| NUVA@2004-05-13 | NUVA | 0.070% | 7.0% | 1580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00183 | 281.1% | -0.5130% | -5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00274 | 171.6% | -0.4695% | -4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00196 | 230.9% | -0.4530% | -4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00257 | 168.1% | -0.4320% | -4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00177 | 193.5% | -0.3423% | -3.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00169 | 199.7% | -0.3372% | -3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00211 | 151.2% | -0.3191% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00176 | 172.2% | -0.3023% | -3.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00308 | 91.1% | 0.2808% | 2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00190 | 146.0% | 0.2777% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **78,283**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
