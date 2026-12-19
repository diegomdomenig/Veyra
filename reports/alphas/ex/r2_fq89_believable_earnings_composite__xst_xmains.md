# r2_fq89_believable_earnings_composite__xst_xmains

Doubt test: __xst at equal FQ2, FQ86 and FQ88 mains, rank residual.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.32 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.36 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3% / 11% / 71% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 4.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 4.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | -0.01 |
| residual Sharpe after momentum and reversal | 0.32 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.14 |
| rank IC x 100 | 0.27 | 0.43 |
| IC t-stat | 4.16 | 4.26 |
| P&L t-stat, gross, unsmoothed | 0.77 | -0.03 |
| Sharpe, gross, best-net half-life | 0.32 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.32** | 0.05 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.26 | 0.21 | 0.05 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.02 | 0.01 | 0.04 | -0.12 | 0.16 | 0.09 | 0.26 | -0.00 | -0.08 | -0.27 | -0.14 | -0.27 | 0.09 | 0.17 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.25 | 0.26 | -0.32% | 0.39% | 3.1% |
| 2 | -0.21 | 0.24 | -0.26% | 0.31% | 2.5% |
| 5 | -0.22 | 0.21 | -0.28% | 0.29% | 2.3% |
| 10 | -0.22 | 0.20 | -0.28% | 0.28% | 2.2% |
| 20 | -0.20 | 0.21 | -0.25% | 0.26% | 2.1% |
| 40 | -0.13 | 0.28 | -0.16% | 0.25% | 2.0% |
| 60 | -0.08 | 0.32 | -0.10% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.27 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.24 | 0.25 | 0.25 | 0.26 | 0.25 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.34 | -0.13 | 0.06 | -0.55 | 0.34 | -0.13 |
| 2013 | -0.09 | -1.30 | -1.79 | -1.94 | -2.58 | -1.30 | -1.79 |
| 2014 | 0.46 | 0.31 | -0.13 | 0.33 | -0.25 | 0.31 | -0.13 |
| 2015 | 0.57 | 2.92 | 2.50 | 2.44 | 1.91 | 2.92 | 2.50 |
| 2016 | 0.16 | -0.20 | -0.60 | -0.13 | -0.63 | -0.20 | -0.60 |
| 2017 | 0.27 | -0.09 | -0.52 | -0.05 | -0.58 | -0.09 | -0.52 |
| 2018 | 0.36 | 1.46 | 1.01 | 1.53 | 0.96 | 1.46 | 1.01 |
| 2019 | 0.36 | 1.02 | 0.59 | 1.61 | 1.09 | 1.02 | 0.59 |
| 2020 | -0.10 | -1.10 | -1.43 | -1.19 | -1.59 | -1.10 | -1.43 |
| 2021 | 0.42 | 0.51 | 0.15 | 0.44 | -0.02 | 0.51 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: -3% of the gross P&L (11% of the absolute contributions); top 10 names: 71%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.43% against 0.40%).
- Against the market: long side 0.40% a year (Sharpe 0.40), short side -0.01% (Sharpe -0.02; positive = its names lagged the market); long share 104%. Raw: long 8.27%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 0.26% | 0.34 | 0.31 |
| mid | 2% | 0.01% | 0.01 | 0.33 |
| high | 32% | 0.13% | 0.20 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.059% | 14.8% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.045% | 11.4% | 2517 |
| IMMU@2004-01-02 |  | 0.045% | 11.4% | 926 |
| MPWR@2004-11-19 | MPWR | 0.045% | 11.3% | 2468 |
| ICPT@2012-10-11 | ICPT | 0.043% | 10.9% | 2014 |
| ARRY@2004-01-02 |  | 0.041% | 10.4% | 1023 |
| TSLA@2010-06-29 | TSLA | -0.040% | -10.1% | 2478 |
| ROKU@2017-09-28 | ROKU | 0.040% | 10.0% | 789 |
| ENTG@2004-01-02 | ENTG | 0.039% | 9.8% | 2479 |
| HA@2004-01-02 | HA | -0.037% | -9.3% | 2370 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00131 | 281.1% | 0.3692% | 9.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00084 | 168.1% | 0.1405% | 3.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00128 | 99.8% | 0.1277% | 3.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00118 | 108.3% | 0.1276% | 3.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00130 | 98.0% | 0.1273% | 3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1259% | -3.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00140 | -86.4% | -0.1213% | -3.1% | yes |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00159 | 76.3% | 0.1211% | 3.0% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00240 | 46.3% | 0.1115% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00037 | 295.4% | 0.1102% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -2% of the gross P&L (11% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.41% against 0.33%).
- Against the market: long side 0.34% a year (Sharpe 0.34), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 110%. Raw: long 8.21%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | 0.38% | 0.48 | 0.31 |
| mid | 7% | 0.02% | 0.03 | 0.33 |
| high | -23% | -0.07% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.049% | 15.0% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.042% | 12.8% | 2391 |
| ICPT@2012-10-11 | ICPT | 0.041% | 12.6% | 2014 |
| IMMU@2004-01-02 |  | 0.040% | 12.2% | 926 |
| NVDA@2004-01-02 | NVDA | 0.039% | 12.1% | 2517 |
| ARRY@2004-01-02 |  | 0.039% | 12.1% | 1023 |
| GME@2004-01-02 | GME | -0.039% | -11.8% | 2285 |
| UNFI@2004-01-02 | UNFI | -0.037% | -11.4% | 2517 |
| ENTG@2004-01-02 | ENTG | 0.036% | 11.0% | 2416 |
| SEDG@2015-03-26 | SEDG | 0.035% | 10.9% | 1421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00126 | 281.1% | 0.3543% | 10.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1573% | -4.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00072 | 168.1% | 0.1205% | 3.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00120 | 99.8% | 0.1194% | 3.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00137 | -86.4% | -0.1181% | -3.6% | yes |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00154 | 76.3% | 0.1177% | 3.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00036 | 295.4% | 0.1076% | 3.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00116 | 92.4% | 0.1076% | 3.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00085 | 121.7% | -0.1037% | -3.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00106 | 98.0% | 0.1037% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.29 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **90,029**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
