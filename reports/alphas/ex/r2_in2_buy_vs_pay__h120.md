# r2_in2_buy_vs_pay__h120

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, decayed over 120 sessions (variant a).

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 423% / 13% / 33% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.35 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.54 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.41 |
| residual Sharpe after momentum and reversal | 0.40 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.44 |
| rank IC x 100 | 0.10 | -0.04 |
| IC t-stat | 1.35 | -0.42 |
| P&L t-stat, gross, unsmoothed | 0.54 | 1.23 |
| Sharpe, gross, best-net half-life | 0.15 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | 0.12 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.40** | -0.17 | 0.03 | 0.32 |
| unsmoothed (h0) | 0.19 | 0.40 | -0.17 | 0.03 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.18 | -0.18 | -0.14 | 0.08 | -0.04 | -0.49 | -0.07 | -0.31 | -0.09 | 0.34 | 0.36 | 0.30 | 0.39 | -0.24 | 0.44 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.19 | -0.42% | 0.43% | 3.4% |
| 2 | -0.29 | 0.15 | -0.40% | 0.36% | 2.9% |
| 5 | -0.27 | 0.14 | -0.39% | 0.34% | 2.7% |
| 10 | -0.26 | 0.14 | -0.37% | 0.32% | 2.6% |
| 20 | -0.24 | 0.14 | -0.35% | 0.31% | 2.4% |
| 40 | -0.21 | 0.15 | -0.32% | 0.29% | 2.3% |
| 60 | -0.22 | 0.13 | -0.33% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.10 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.13 | -0.55 | 0.13 | -0.55 | 0.11 | -0.39 |
| 2013 | 0.37 | 1.97 | 1.29 | 1.97 | 1.29 | 2.48 | 1.93 |
| 2014 | -0.12 | -1.58 | -2.17 | -1.58 | -2.17 | -0.46 | -0.95 |
| 2015 | -0.21 | -0.35 | -0.81 | -0.35 | -0.81 | -0.82 | -1.17 |
| 2016 | -0.10 | 1.63 | 1.06 | 1.63 | 1.06 | 1.83 | 1.43 |
| 2017 | 0.56 | 0.95 | 0.34 | 0.95 | 0.34 | 0.61 | 0.14 |
| 2018 | 0.05 | -0.41 | -0.96 | -0.41 | -0.96 | -0.44 | -0.84 |
| 2019 | 0.73 | 1.61 | 1.20 | 1.61 | 1.20 | 1.37 | 1.08 |
| 2020 | 0.01 | -1.12 | -1.48 | -1.12 | -1.48 | -1.20 | -1.46 |
| 2021 | -0.41 | 0.20 | -0.27 | 0.20 | -0.27 | -0.23 | -0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 423% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.37% against 0.26%).
- Against the market: long side 0.28% a year (Sharpe 0.19), short side -0.04% (Sharpe -0.06; positive = its names lagged the market); long share 117%. Raw: long 8.16%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 0.27% | 0.35 | 0.34 |
| mid | 64% | 0.17% | 0.22 | 0.33 |
| high | -69% | -0.18% | -0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.047% | 17.9% | 1762 |
| AVII@2004-01-02 | SRPT | 0.037% | 14.2% | 2328 |
| GME@2004-01-02 | GME | -0.037% | -14.0% | 2285 |
| BLNK@2018-02-14 | BLNK | 0.036% | 13.8% | 336 |
| UPWK@2018-10-03 | UPWK | 0.036% | 13.7% | 568 |
| TDW@2004-01-02 | TDW | -0.031% | -12.0% | 1465 |
| TROX@2012-06-18 | TROX | -0.030% | -11.3% | 1658 |
| RCAP@2013-06-05 | RCAP | -0.029% | -11.2% | 252 |
| TDG@2006-03-15 | TDG | 0.029% | 11.2% | 2517 |
| CWEI@2004-01-02 |  | 0.028% | 10.8% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00125 | 193.5% | 0.2418% | 9.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00119 | 199.7% | 0.2369% | 9.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00164 | 95.1% | 0.1557% | 5.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00084 | 171.6% | 0.1435% | 5.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00122 | 112.2% | 0.1363% | 5.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1313% | -5.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00124 | 96.0% | 0.1194% | 4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00042 | 281.1% | -0.1185% | -4.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00186 | -62.3% | -0.1157% | -4.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00180 | 62.1% | 0.1121% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.17 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **21,982**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
