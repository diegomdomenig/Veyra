# r2_ma63_subindustry_etf_momentum__indmom_ctrl

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: control: SIC2 industry momentum, the members' mean log return summed over rows t-126 .. t-1; market+style neutral (industry neutralisation removes it).

Family MA, catalogue idea MA63; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 2.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.39 |
| annual return, net of 5 bps | 2.41% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / 1.37% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.94.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.33 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.46 | 0.21 |
| residual Sharpe after momentum and reversal | 0.52 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.30 |
| rank IC x 100 | 0.46 | 0.42 |
| IC t-stat | 2.21 | 1.63 |
| P&L t-stat, gross, unsmoothed | 1.53 | 0.74 |
| Sharpe, gross, best-net half-life | 0.62 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.52** | 0.72 | -0.08 | 0.73 |
| unsmoothed (h0) | 0.46 | 0.53 | 0.51 | -0.31 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.17 | 0.13 | 0.07 | -0.05 | 0.01 | 0.69 | 0.10 | 0.24 | 0.15 | -0.34 | -0.34 | -0.31 | -0.23 | 0.22 | 0.56 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.46 | -0.03% | 1.87% | 14.8% |
| 2 | 0.28 | 0.51 | 1.26% | 0.81% | 6.4% |
| 5 | 0.36 | 0.54 | 1.65% | 0.56% | 4.4% |
| 10 | 0.42 | 0.57 | 1.91% | 0.45% | 3.5% |
| 20 | 0.46 | 0.60 | 2.15% | 0.38% | 3.0% |
| 40 | 0.49 | 0.61 | 2.31% | 0.34% | 2.7% |
| 60 | 0.50 | 0.62 | 2.41% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.46 | 0.50 | 0.45 | 0.47 | 0.50 | 0.50 | 0.53 | 0.51 | 0.50 | 0.50 | 0.53 | 0.51 | 0.46 | 0.47 | 0.40 | 0.46 | 0.47 | 0.48 | 0.49 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.78 | 1.39 | 1.21 | 1.10 | 0.38 | 1.39 | 1.21 |
| 2013 | 0.72 | 1.47 | 1.25 | 1.17 | 0.33 | 1.47 | 1.25 |
| 2014 | 0.20 | -0.45 | -0.64 | 0.88 | 0.33 | -0.45 | -0.64 |
| 2015 | 1.01 | 1.12 | 1.03 | 0.96 | 0.56 | 1.12 | 1.03 |
| 2016 | -0.04 | -0.91 | -1.07 | -0.10 | -0.81 | -0.91 | -1.07 |
| 2017 | -0.12 | -0.41 | -0.55 | -0.24 | -0.76 | -0.41 | -0.55 |
| 2018 | 0.76 | 1.29 | 1.14 | 0.79 | 0.12 | 1.29 | 1.14 |
| 2019 | 0.38 | 0.54 | 0.41 | 0.36 | -0.26 | 0.54 | 0.41 |
| 2020 | 1.25 | 1.31 | 1.24 | 0.71 | 0.49 | 1.31 | 1.24 |
| 2021 | -0.33 | 0.45 | 0.31 | -0.59 | -1.16 | 0.45 | 0.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: 4% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.70% against 2.98%).
- Against the market: long side 1.62% a year (Sharpe 0.68), short side 1.37% (Sharpe 0.48; positive = its names lagged the market); long share 54%. Raw: long 9.48%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.63% | 0.36 | 0.33 |
| mid | 43% | 1.28% | 0.73 | 0.33 |
| high | 36% | 1.07% | 0.54 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.098% | 3.3% | 2285 |
| CDE@2004-01-02 | CDE | 0.052% | 1.7% | 1968 |
| CLF@2004-01-02 | CLF | 0.046% | 1.6% | 2223 |
| WLT@2004-01-02 | WLT | 0.043% | 1.5% | 670 |
| AMC@2013-12-18 | AMC | 0.041% | 1.4% | 1491 |
| FCX@2004-01-02 | FCX | 0.038% | 1.3% | 2497 |
| CDIS@2004-01-02 | HLX | 0.036% | 1.2% | 1968 |
| AVII@2004-01-02 | SRPT | 0.036% | 1.2% | 2328 |
| NVDA@2004-01-02 | NVDA | 0.034% | 1.1% | 2517 |
| BTU@2017-04-04 | BTU | 0.032% | 1.1% | 631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00155 | 199.7% | 0.3106% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00172 | 146.0% | -0.2514% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2270% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00168 | 134.8% | 0.2265% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00154 | 140.1% | 0.2160% | 0.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00258 | 68.6% | 0.1773% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00173 | 95.2% | 0.1645% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1639% | 0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00140 | 114.4% | -0.1602% | -0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00169 | 92.7% | 0.1568% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 14% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.86% against 2.09%).
- Against the market: long side 0.82% a year (Sharpe 0.36), short side 1.27% (Sharpe 0.49; positive = its names lagged the market); long share 39%. Raw: long 8.69%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.68% | 0.42 | 0.33 |
| mid | 35% | 0.73% | 0.45 | 0.33 |
| high | 32% | 0.68% | 0.36 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.087% | 4.2% | 2285 |
| AMC@2013-12-18 | AMC | 0.059% | 2.8% | 1491 |
| AVII@2004-01-02 | SRPT | 0.034% | 1.6% | 2328 |
| CDE@2004-01-02 | CDE | 0.033% | 1.6% | 1968 |
| FCX@2004-01-02 | FCX | 0.032% | 1.6% | 2497 |
| STRP@2013-08-01 |  | 0.030% | 1.4% | 565 |
| ESI@2004-01-02 | ESI | 0.029% | 1.4% | 691 |
| SM@2004-01-02 | SM | 0.028% | 1.4% | 2307 |
| SKX@2004-01-02 | SKX | -0.028% | -1.4% | 2517 |
| WLT@2004-01-02 | WLT | 0.028% | 1.4% | 670 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 230.9% | 0.2704% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00112 | 199.7% | 0.2246% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00192 | 95.2% | 0.1827% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00111 | 151.2% | 0.1677% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1307% | 0.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00190 | 68.6% | 0.1304% | 0.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00095 | 130.0% | 0.1236% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00086 | 134.8% | 0.1166% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00117 | 99.8% | 0.1163% | 0.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00101 | 114.4% | -0.1160% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.34 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **84,898**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
