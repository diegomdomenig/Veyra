# r2_fl34_nt_late_filing_drift__bin21

FL34 late-filing drift, plain: -1 for a firm with an NT 10-K / NT 10-Q notice (known by 15:30, member on the known day) known on rows t-20 .. t (held 21 sessions: the short-hold reading); others 0, sessions with none NaN.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -85% / 40% / -61% |
| rank IC (1 session ahead), mean | -0.0034 |
| IC information ratio, annualised | -0.46 |
| IC t-stat (Newey-West, 10 lags) | -1.34 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.67% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 2.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.60 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | -0.05 |
| residual Sharpe after momentum and reversal | 0.58 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.59 |
| rank IC x 100 | -0.34 | 0.13 |
| IC t-stat | -1.34 | 0.76 |
| P&L t-stat, gross, unsmoothed | 0.07 | -0.17 |
| Sharpe, gross, best-net half-life | 0.64 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.48 |
| best-net half-life | 60 | 40 |
| style R² | 0.05 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.64 | **0.58** | 0.16 | 0.00 | 0.04 |
| unsmoothed (h0) | 0.02 | 0.03 | 0.06 | -0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.02 | 0.02 | 0.01 | -0.07 | 0.18 | 0.01 | 0.06 | 0.08 | -0.11 | -0.10 | -0.08 | -0.09 | 0.04 | 0.05 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.02 | -1.95% | 1.92% | 15.2% |
| 2 | -0.10 | 0.16 | -0.62% | 1.43% | 11.4% |
| 5 | 0.08 | 0.32 | 0.44% | 1.11% | 8.8% |
| 10 | 0.19 | 0.40 | 0.95% | 0.79% | 6.3% |
| 20 | 0.41 | 0.59 | 1.82% | 0.55% | 4.4% |
| 40 | 0.46 | 0.64 | 1.80% | 0.44% | 3.5% |
| 60 | 0.46 | 0.64 | 1.67% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.34 | -0.36 | -0.35 | -0.36 | -0.33 | -0.28 | -0.25 | -0.26 | -0.40 | -0.38 | -0.45 | -0.39 | -0.44 | -0.43 | -0.37 | -0.26 | -0.35 | -0.43 | -0.46 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.96 | -1.22 | -1.42 | 0.89 | 0.50 | -1.22 | -1.42 |
| 2013 | -0.47 | 1.23 | 1.00 | 0.85 | 0.49 | 1.23 | 1.00 |
| 2014 | -2.42 | 1.66 | 1.42 | -0.36 | -0.77 | 1.66 | 1.42 |
| 2015 | 0.16 | 0.31 | 0.14 | 0.53 | 0.13 | 0.31 | 0.14 |
| 2016 | 0.59 | -0.24 | -0.44 | -1.13 | -1.53 | -0.24 | -0.44 |
| 2017 | -0.37 | 1.66 | 1.45 | 0.22 | -0.10 | 1.66 | 1.45 |
| 2018 | 0.77 | 2.77 | 2.59 | 0.52 | 0.19 | 2.77 | 2.59 |
| 2019 | 0.55 | -0.26 | -0.46 | 0.16 | -0.20 | -0.26 | -0.46 |
| 2020 | -0.08 | 1.37 | 1.22 | 0.47 | 0.24 | 1.37 | 1.22 |
| 2021 | -0.80 | -0.27 | -0.42 | -0.94 | -1.10 | -0.27 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.64

- Top 1% of name-days: -85% of the gross P&L (40% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 2.00% against 2.32%).
- Against the market: long side -0.09% a year (Sharpe -0.05), short side 2.39% (Sharpe 0.61; positive = its names lagged the market); long share -4%. Raw: long 7.77%, short -5.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 1.77% | 0.65 | 0.45 |
| mid | -15% | -0.36% | -0.16 | 0.32 |
| high | 39% | 0.91% | 0.52 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLR@2004-01-02 | FLR | -0.362% | -15.6% | 2517 |
| GVA@2004-01-02 | GVA | -0.332% | -14.3% | 2517 |
| BE@2018-07-25 | BE | -0.331% | -14.2% | 542 |
| PUMP@2017-03-17 | PUMP | 0.311% | 13.4% | 525 |
| TERP@2014-07-18 |  | -0.223% | -9.6% | 1281 |
| TWGP@2004-10-21 | TWGP | 0.220% | 9.5% | 462 |
| NVAX@2004-01-02 | NVAX | -0.200% | -8.6% | 981 |
| CWEI@2004-01-02 |  | -0.180% | -7.8% | 1340 |
| SUPN@2012-05-01 | SUPN | -0.166% | -7.1% | 1638 |
| TSLA@2010-06-29 | TSLA | -0.163% | -7.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-02-13 | MX@2011-03-11 | MX | -0.02929 | -49.9% | 1.4627% | 6.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.02214 | 64.9% | -1.4363% | -6.2% |  |
| 2019-03-25 | AVYA@2018-01-17 | AVYA | -0.04146 | 32.6% | -1.3494% | -5.8% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.03022 | -41.8% | 1.2620% | 5.4% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02862 | 39.7% | -1.1373% | -4.9% |  |
| 2021-04-23 | GMHI@2019-03-25 | LAZR | -0.06032 | 18.0% | -1.0883% | -4.7% |  |
| 2012-02-09 | DMND@2005-07-21 | DMND | -0.02908 | -36.9% | 1.0732% | 4.6% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.02701 | 37.6% | -1.0164% | -4.4% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.02939 | -33.5% | 0.9847% | 4.2% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | -0.03151 | 30.5% | -0.9621% | -4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -1075% of the gross P&L (54% of the absolute contributions); top 10 names: -1129%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.05% against 0.17%).
- Against the market: long side 0.81% a year (Sharpe 0.34), short side -0.65% (Sharpe -0.09; positive = its names lagged the market); long share 509%. Raw: long 5.19%, short -5.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 842% | 1.43% | 0.26 | 0.33 |
| mid | -251% | -0.42% | -0.10 | 0.25 |
| high | -492% | -0.83% | -0.27 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDP@2004-01-02 |  | -0.996% | -588.4% | 1960 |
| GY@2004-01-02 | AJRD | -0.945% | -558.4% | 1799 |
| GEF@2004-01-02 | GEF | 0.578% | 341.3% | 1960 |
| TPNL@2018-08-10 | PAYS | -0.547% | -323.2% | 231 |
| HLF@2004-12-16 | HLF | -0.546% | -322.7% | 1960 |
| PPC@2009-12-29 | PPC | -0.536% | -316.6% | 1943 |
| LAYN@2004-01-02 | LAYN | 0.533% | 314.8% | 820 |
| PUMP@2017-03-17 | PUMP | 0.530% | 313.3% | 367 |
| CLSK@2020-01-24 | CLSK | 0.484% | 286.0% | 176 |
| BE@2018-07-25 | BE | -0.465% | -274.6% | 395 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-09-24 | MDP@2004-01-02 | MDP | -0.36107 | 25.4% | -9.1775% | -542.7% |  |
| 2018-04-24 | APPY@2007-08-28 | RIOT | -0.23827 | 15.7% | -3.7468% | -221.6% |  |
| 2017-11-08 | PPC@2009-12-29 | PPC | -0.40720 | 8.8% | -3.5694% | -211.1% |  |
| 2020-04-14 | BE@2018-07-25 | BE | -0.14809 | 22.9% | -3.3907% | -200.5% |  |
| 2015-04-24 | SMTC@2004-01-02 | SMTC | -0.42923 | -7.5% | 3.1982% | 189.1% |  |
| 2019-05-21 | CIR@2004-01-02 | CIR | -0.07597 | 40.2% | -3.0578% | -180.8% |  |
| 2013-10-16 | GY@2004-01-02 | GY | -0.34280 | -8.7% | 2.9683% | 175.5% |  |
| 2021-04-23 | GMHI@2019-03-25 | LAZR | -0.16075 | 18.0% | -2.9002% | -171.5% |  |
| 2021-04-21 | GMHI@2019-03-25 | LAZR | -0.16165 | 15.2% | -2.4596% | -145.5% |  |
| 2021-04-26 | GMHI@2019-03-25 | LAZR | -0.16064 | 15.0% | -2.4118% | -142.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.09 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **40,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
