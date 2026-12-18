# r2_pa7_resid_on_id_split__tri_l0_exj

__tri_l0 with no position for 5 sessions after a JUMP day ([exJ]).

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.43** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.16 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.48 / 1.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 12% / 9% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 2.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.23 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 10.4% |
| cost-model cost a year | 2.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 1.29% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.43 | 0.91 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 0.91 |
| residual Sharpe after momentum and reversal | 1.16 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 1.48 | 0.95 |
| rank IC x 100 | 0.23 | 0.22 |
| IC t-stat | 2.49 | 2.24 |
| P&L t-stat, gross, unsmoothed | 3.23 | 2.50 |
| Sharpe, gross, best-net half-life | 1.40 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.35 |
| best-net half-life | 5 | 60 |
| style R² | 0.35 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.43 | **1.16** | 0.05 | 0.33 | 0.39 |
| unsmoothed (h0) | 1.36 | 1.08 | 0.06 | 0.43 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.28 | 0.04 | -0.11 | 0.08 | 0.22 | 0.10 | -0.52 | 0.11 | -0.12 | -0.03 | 0.10 | 0.04 | 0.07 | 0.08 | 0.35 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 1.36 | -0.85% | 3.72% | 29.5% |
| 2 | 0.43 | 1.43 | 0.87% | 1.78% | 14.1% |
| 5 | 0.58 | 1.40 | 1.08% | 1.31% | 10.4% |
| 10 | 0.54 | 1.28 | 0.97% | 1.10% | 8.7% |
| 20 | 0.46 | 1.13 | 0.85% | 0.97% | 7.7% |
| 40 | 0.41 | 1.00 | 0.77% | 0.88% | 7.0% |
| 60 | 0.38 | 0.94 | 0.73% | 0.84% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.24 | 0.27 | 0.27 | 0.25 | 0.25 | 0.23 | 0.21 | 0.20 | 0.22 | 0.23 | 0.20 | 0.21 | 0.18 | 0.17 | 0.16 | 0.13 | 0.09 | 0.07 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 1.41 | -0.38 | 1.27 | -2.28 | 1.95 | 0.61 |
| 2013 | 0.22 | 1.97 | -0.03 | 2.45 | -1.37 | 1.73 | 0.19 |
| 2014 | 0.30 | 0.59 | -0.94 | 0.77 | -2.11 | -0.11 | -1.32 |
| 2015 | 0.25 | 1.55 | -0.13 | 1.96 | -1.39 | 0.98 | -0.26 |
| 2016 | 0.26 | 1.40 | 0.09 | 1.14 | -1.45 | 1.40 | 0.40 |
| 2017 | 0.40 | 1.18 | -0.66 | 1.52 | -2.07 | 1.22 | -0.20 |
| 2018 | 0.38 | 2.17 | 0.59 | 2.57 | -0.46 | 1.90 | 0.69 |
| 2019 | -0.26 | 0.35 | -1.16 | -0.44 | -3.37 | 0.71 | -0.47 |
| 2020 | 0.46 | 2.08 | 1.65 | 2.08 | 1.38 | 2.08 | 1.71 |
| 2021 | 0.32 | 2.92 | 1.90 | 2.46 | 0.61 | 2.86 | 2.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.43

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.48 (return a year 2.90% against 2.90%).
- Against the market: long side 1.52% a year (Sharpe 1.43), short side 1.38% (Sharpe 1.27; positive = its names lagged the market); long share 52%. Raw: long 9.40%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.74% | 0.83 | 0.33 |
| mid | 39% | 1.13% | 1.22 | 0.33 |
| high | 36% | 1.04% | 1.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.044% | 1.5% | 1986 |
| GME@2004-01-02 | GME | 0.044% | 1.5% | 2174 |
| TGI@2004-01-02 | TGI | 0.041% | 1.4% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.034% | 1.2% | 1776 |
| GLNG@2004-01-02 | GLNG | 0.033% | 1.1% | 2517 |
| TK@2004-01-02 | TK | -0.029% | -1.0% | 1742 |
| SEDG@2015-03-26 | SEDG | 0.027% | 0.9% | 1398 |
| GKOS@2015-06-25 | GKOS | 0.027% | 0.9% | 1293 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 0.9% | 2227 |
| HRTX@2014-01-23 | HRTX | 0.026% | 0.9% | 1566 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00115 | 170.8% | 0.1970% | 0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00153 | 103.9% | 0.1586% | 0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00090 | 151.2% | -0.1365% | -0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00116 | 112.2% | -0.1300% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00117 | 108.0% | -0.1262% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1233% | -0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00090 | 130.0% | 0.1164% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1157% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1065% | 0.4% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00143 | -74.4% | -0.1062% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.36

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.40 (return a year 3.09% against 3.13%).
- Against the market: long side 1.70% a year (Sharpe 1.38), short side 1.43% (Sharpe 1.21; positive = its names lagged the market); long share 54%. Raw: long 9.58%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.77% | 0.82 | 0.33 |
| mid | 40% | 1.24% | 1.18 | 0.33 |
| high | 36% | 1.12% | 1.18 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.049% | 1.6% | 1933 |
| GLNG@2004-01-02 | GLNG | 0.038% | 1.2% | 2452 |
| TGI@2004-01-02 | TGI | 0.035% | 1.1% | 2408 |
| GME@2004-01-02 | GME | 0.034% | 1.1% | 2052 |
| TK@2004-01-02 | TK | -0.031% | -1.0% | 1690 |
| PTCT@2013-06-20 | PTCT | 0.029% | 0.9% | 1708 |
| GBX@2004-01-02 | GBX | 0.027% | 0.9% | 2451 |
| CSTM@2013-05-23 | CSTM | 0.027% | 0.9% | 1506 |
| SPWRA@2008-09-30 | SPWR | 0.026% | 0.8% | 2152 |
| PCR@2004-01-02 | TPC | 0.026% | 0.8% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1977% | 0.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00152 | 103.9% | 0.1577% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00113 | 112.2% | -0.1272% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1225% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1193% | -0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00107 | 108.0% | -0.1159% | -0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00065 | 171.6% | 0.1118% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00117 | 95.1% | -0.1112% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1081% | 0.3% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00198 | 52.8% | -0.1045% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.25 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **21,716**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
