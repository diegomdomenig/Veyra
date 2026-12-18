# r2_fq2_cbop_true__chg

Change of the main score against the same firm's value 4 quarters earlier (improving cash profitability).

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.40 / -0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.05 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 276% / 12% / 84% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.12 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 4.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / -0.30% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 69% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | -0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.20 | -0.40 |
| residual Sharpe after momentum and reversal | -0.40 | -0.50 |
| Sharpe, gross, returns clipped at ±30% | -0.05 | -0.28 |
| rank IC x 100 | 0.30 | 0.30 |
| IC t-stat | 4.12 | 3.82 |
| P&L t-stat, gross, unsmoothed | -0.62 | -1.25 |
| Sharpe, gross, best-net half-life | -0.20 | -0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.75 |
| best-net half-life | 0 | 60 |
| style R² | 0.24 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.20 | **-0.40** | 0.15 | -0.00 | 0.19 |
| unsmoothed (h0) | -0.20 | -0.40 | 0.15 | -0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.13 | -0.01 | 0.01 | -0.01 | -0.07 | 0.39 | -0.01 | 0.15 | 0.11 | -0.14 | -0.14 | 0.02 | -0.08 | 0.29 | 0.24 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.20 | -1.01% | 0.44% | 3.5% |
| 2 | -0.70 | -0.30 | -1.10% | 0.38% | 3.0% |
| 5 | -0.76 | -0.37 | -1.20% | 0.36% | 2.9% |
| 10 | -0.80 | -0.42 | -1.25% | 0.35% | 2.7% |
| 20 | -0.79 | -0.42 | -1.24% | 0.33% | 2.6% |
| 40 | -0.72 | -0.36 | -1.15% | 0.32% | 2.5% |
| 60 | -0.65 | -0.30 | -1.06% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.27 | 0.25 | 0.25 | 0.24 | 0.22 | 0.22 | 0.21 | 0.20 | 0.20 | 0.19 | 0.18 | 0.17 | 0.16 | 0.15 | 0.15 | 0.15 | 0.15 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 1.24 | 0.69 | 1.24 | 0.69 | 1.24 | 0.69 |
| 2013 | -0.07 | -1.59 | -2.16 | -1.59 | -2.16 | -1.59 | -2.16 |
| 2014 | 0.44 | 0.25 | -0.33 | 0.25 | -0.33 | 0.25 | -0.33 |
| 2015 | 0.79 | 0.92 | 0.49 | 0.92 | 0.49 | 0.92 | 0.49 |
| 2016 | 0.22 | -0.81 | -1.30 | -0.81 | -1.30 | -0.81 | -1.30 |
| 2017 | 0.72 | 0.62 | 0.21 | 0.62 | 0.21 | 0.62 | 0.21 |
| 2018 | 0.27 | -0.23 | -0.67 | -0.23 | -0.67 | -0.23 | -0.67 |
| 2019 | -0.42 | -1.54 | -1.99 | -1.54 | -1.99 | -1.54 | -1.99 |
| 2020 | 0.07 | -1.00 | -1.33 | -1.00 | -1.33 | -1.00 | -1.33 |
| 2021 | 0.23 | 0.28 | -0.10 | 0.28 | -0.10 | 0.28 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.20

- Top 1% of name-days: 276% of the gross P&L (12% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.08% against -0.32%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side -0.30% (Sharpe -0.18; positive = its names lagged the market); long share 4%. Raw: long 7.85%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 145% | -0.46% | -0.49 | 0.32 |
| mid | -169% | 0.54% | 0.57 | 0.33 |
| high | 125% | -0.40% | -0.42 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.112% | 35.4% | 2285 |
| KPTI@2013-11-06 | KPTI | -0.062% | 19.5% | 1628 |
| TEX@2004-01-02 | TEX | -0.058% | 18.4% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.057% | -17.9% | 2225 |
| STRP@2013-08-01 |  | -0.054% | 17.0% | 565 |
| UNFI@2004-01-02 | UNFI | 0.049% | -15.4% | 2330 |
| CENX@2004-01-02 | CENX | -0.046% | 14.3% | 1669 |
| AAOI@2013-09-26 | AAOI | 0.043% | -13.5% | 1553 |
| ANGI@2011-11-17 | ANGI | -0.041% | 13.0% | 1669 |
| ITCI@2014-01-31 | ITCI | -0.041% | 13.0% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00131 | 295.4% | 0.3869% | -12.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00193 | 134.8% | -0.2603% | 8.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00142 | 171.6% | -0.2440% | 7.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00138 | 170.8% | -0.2351% | 7.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2239% | 7.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00201 | 103.9% | -0.2091% | 6.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00119 | 168.1% | -0.2006% | 6.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00132 | 151.2% | -0.2001% | 6.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00137 | 145.0% | -0.1990% | 6.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00145 | 130.4% | 0.1889% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | 0.48 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **53,888**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
