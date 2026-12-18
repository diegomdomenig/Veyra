# r2_fq4_sbc_burden

Stock-pay burden: -(TTM stock pay / TTM gross profit), 0.4 x revenue where gross profit is missing, clipped at -2; stock pay 0 where untagged with CFO; ex-financials.

Family FU-Q, catalogue idea FQ4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.41** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.26 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.41 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 13% / -18% |
| rank IC (1 session ahead), mean | -0.0022 |
| IC information ratio, annualised | -0.40 |
| IC t-stat (Newey-West, 10 lags) | -1.23 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.26 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -2.12% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.53% / -0.99% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 75% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.41 | -0.25 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | -0.41 | -0.27 |
| residual Sharpe after momentum and reversal | -0.26 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.41 | -0.21 |
| rank IC x 100 | -0.22 | 0.09 |
| IC t-stat | -1.23 | 0.43 |
| P&L t-stat, gross, unsmoothed | -1.26 | -0.82 |
| Sharpe, gross, best-net half-life | -0.41 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.36 |
| best-net half-life | 0 | 40 |
| style R² | 0.75 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.41 | **-0.26** | -0.42 | 0.00 | 0.28 |
| unsmoothed (h0) | -0.41 | -0.26 | -0.42 | 0.00 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.07 | -0.44 | -0.03 | 0.03 | -0.20 | -0.48 | 0.00 | -0.46 | 0.10 | 0.46 | 0.46 | 0.57 | 0.53 | -0.42 | 0.75 | -1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | -0.41 | -2.12% | 0.37% | 2.9% |
| 2 | -0.59 | -0.43 | -2.13% | 0.31% | 2.5% |
| 5 | -0.59 | -0.44 | -2.12% | 0.29% | 2.3% |
| 10 | -0.59 | -0.44 | -2.13% | 0.28% | 2.3% |
| 20 | -0.61 | -0.46 | -2.15% | 0.28% | 2.2% |
| 40 | -0.60 | -0.45 | -2.10% | 0.28% | 2.2% |
| 60 | -0.62 | -0.47 | -2.13% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.22 | -0.23 | -0.23 | -0.23 | -0.23 | -0.22 | -0.22 | -0.22 | -0.23 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 | -0.21 | -0.22 | -0.22 | -0.22 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.71 | 0.35 | 0.71 | 0.35 | 0.71 | 0.35 |
| 2013 | 0.42 | 0.05 | -0.31 | 0.05 | -0.31 | 0.05 | -0.31 |
| 2014 | -0.17 | -1.04 | -1.30 | -1.04 | -1.30 | -1.04 | -1.30 |
| 2015 | -0.67 | -1.62 | -1.80 | -1.62 | -1.80 | -1.62 | -1.80 |
| 2016 | 0.63 | 1.72 | 1.55 | 1.72 | 1.55 | 1.72 | 1.55 |
| 2017 | -0.66 | -1.25 | -1.45 | -1.25 | -1.45 | -1.25 | -1.45 |
| 2018 | -0.84 | -1.78 | -1.98 | -1.78 | -1.98 | -1.78 | -1.98 |
| 2019 | -0.43 | -0.60 | -0.78 | -0.60 | -0.78 | -0.60 | -0.78 |
| 2020 | -1.46 | -1.54 | -1.65 | -1.54 | -1.65 | -1.54 | -1.65 |
| 2021 | 0.74 | 1.29 | 1.15 | 1.29 | 1.15 | 1.29 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.41

- Top 1% of name-days: -16% of the gross P&L (13% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -1.47% against -1.50%).
- Against the market: long side -0.53% a year (Sharpe -0.30), short side -0.99% (Sharpe -0.44; positive = its names lagged the market); long share 35%. Raw: long 7.34%, short -8.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | 0.31% | 0.22 | 0.33 |
| mid | 43% | -0.64% | -0.43 | 0.33 |
| high | 78% | -1.18% | -0.81 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.108% | 7.2% | 2478 |
| GME@2004-01-02 | GME | 0.099% | -6.6% | 2285 |
| STRP@2013-08-01 |  | 0.091% | -6.0% | 565 |
| UBNT@2011-10-14 | UI | 0.068% | -4.5% | 2307 |
| HEES@2006-01-31 | HEES | 0.066% | -4.4% | 2412 |
| BLNK@2018-02-14 | BLNK | 0.064% | -4.3% | 336 |
| AMZN@2004-01-02 | AMZN | -0.062% | 4.1% | 2517 |
| ADPT@2014-06-25 | ADPT | -0.060% | 4.0% | 442 |
| SGMS@2004-01-02 | SGMS | 0.059% | -3.9% | 2358 |
| CWEI@2004-01-02 |  | 0.056% | -3.7% | 1296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00223 | 151.2% | 0.3372% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00192 | 134.8% | 0.2591% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00165 | 146.0% | 0.2408% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00212 | 103.9% | 0.2200% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00084 | 230.9% | -0.1937% | 1.3% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00254 | -71.8% | -0.1827% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00161 | 112.4% | 0.1805% | -1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00191 | 92.7% | 0.1773% | -1.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00153 | 98.0% | -0.1499% | 1.0% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00308 | 48.3% | 0.1490% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.11 | -0.65 |

## Trials

Trials in this window, every evaluation counted: **54,938**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
