# r2_ma15_overnight_macro_gap__usd_level_ctrl

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: control: the within-industry joint USD exposure Bw(USD) alone, no shock (the book the USD term times).

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.37 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / 40% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.00 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.00% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | -0.21 |
| residual Sharpe after momentum and reversal | 0.18 | -0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | -0.13 |
| rank IC x 100 | 0.12 | 0.04 |
| IC t-stat | 1.57 | 0.45 |
| P&L t-stat, gross, unsmoothed | 0.79 | -0.73 |
| Sharpe, gross, best-net half-life | 0.35 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.35 | **0.18** | 0.14 | 0.01 | 0.22 |
| unsmoothed (h0) | 0.24 | 0.08 | 0.15 | -0.01 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | 0.15 | 0.03 | 0.00 | 0.04 | 0.40 | -0.02 | 0.32 | 0.08 | -0.25 | -0.29 | -0.24 | -0.25 | 0.25 | 0.27 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.24 | -0.26% | 0.35% | 2.8% |
| 2 | -0.14 | 0.25 | -0.20% | 0.31% | 2.4% |
| 5 | -0.12 | 0.26 | -0.17% | 0.29% | 2.3% |
| 10 | -0.09 | 0.28 | -0.13% | 0.27% | 2.1% |
| 20 | -0.05 | 0.31 | -0.07% | 0.25% | 2.0% |
| 40 | -0.02 | 0.34 | -0.02% | 0.24% | 1.9% |
| 60 | -0.00 | 0.35 | -0.00% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.02 | -0.42 | -0.29 | -0.82 | 0.02 | -0.42 |
| 2013 | 0.36 | 1.37 | 0.88 | 2.25 | 1.59 | 1.37 | 0.88 |
| 2014 | 0.20 | 0.29 | -0.20 | 0.26 | -0.39 | 0.29 | -0.20 |
| 2015 | 0.11 | 2.06 | 1.53 | 1.82 | 1.14 | 2.06 | 1.53 |
| 2016 | -0.26 | -0.09 | -0.52 | -0.44 | -0.93 | -0.09 | -0.52 |
| 2017 | -0.01 | -0.36 | -0.87 | -0.44 | -1.05 | -0.36 | -0.87 |
| 2018 | 0.61 | 1.54 | 1.16 | 1.47 | 1.01 | 1.54 | 1.16 |
| 2019 | -0.20 | -0.82 | -1.12 | -1.11 | -1.45 | -0.82 | -1.12 |
| 2020 | 0.44 | 1.08 | 0.85 | 0.78 | 0.50 | 1.08 | 0.85 |
| 2021 | -0.01 | -1.26 | -1.64 | -1.07 | -1.47 | -1.26 | -1.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.35

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.49% against 0.48%).
- Against the market: long side 0.79% a year (Sharpe 0.77), short side -0.31% (Sharpe -0.25; positive = its names lagged the market); long share 164%. Raw: long 8.66%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -115% | -0.55% | -0.66 | 0.31 |
| mid | 147% | 0.71% | 0.92 | 0.32 |
| high | 68% | 0.33% | 0.39 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.055% | -11.5% | 2285 |
| NVDA@2004-01-02 | NVDA | 0.046% | 9.6% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.042% | 8.7% | 2517 |
| BYD@2004-01-02 | BYD | 0.034% | 7.0% | 2517 |
| CLR@2007-05-15 | CLR | 0.033% | 6.9% | 2517 |
| TWP@2004-01-02 | TREX | 0.032% | 6.6% | 2517 |
| RRR@2016-04-27 | RRR | 0.031% | 6.4% | 858 |
| CDN@2004-01-02 | CDNS | 0.031% | 6.4% | 2517 |
| WLL@2004-01-02 | WLL | -0.031% | -6.4% | 2077 |
| MED@2004-01-02 | MED | 0.030% | 6.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00108 | 114.4% | 0.1235% | 2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00085 | 134.8% | -0.1150% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00049 | 230.9% | 0.1137% | 2.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00097 | 103.9% | -0.1005% | -2.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00108 | 92.6% | 0.1003% | 2.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00084 | 112.4% | 0.0942% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00053 | 171.6% | -0.0906% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00062 | 146.0% | 0.0903% | 1.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00090 | 95.9% | -0.0860% | -1.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00102 | 83.9% | 0.0855% | 1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 13% of the gross P&L (11% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.33% against 0.34%).
- Against the market: long side 0.75% a year (Sharpe 0.73), short side -0.42% (Sharpe -0.32; positive = its names lagged the market); long share 227%. Raw: long 8.62%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -166% | -0.56% | -0.67 | 0.31 |
| mid | 216% | 0.73% | 0.96 | 0.33 |
| high | 50% | 0.17% | 0.20 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.043% | 12.9% | 2517 |
| GME@2004-01-02 | GME | -0.042% | -12.4% | 2285 |
| BYD@2004-01-02 | BYD | 0.042% | 12.3% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.039% | 11.7% | 2517 |
| CLR@2007-05-15 | CLR | 0.039% | 11.6% | 2517 |
| WLL@2004-01-02 | WLL | -0.037% | -10.9% | 2077 |
| GES@2004-01-02 | GES | 0.033% | 9.7% | 2517 |
| RRR@2016-04-27 | RRR | 0.033% | 9.7% | 858 |
| SM@2004-01-02 | SM | -0.032% | -9.4% | 2307 |
| OLN@2004-01-02 | OLN | 0.031% | 9.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00076 | 230.9% | 0.1754% | 5.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00117 | 114.4% | 0.1334% | 4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00067 | 171.6% | -0.1156% | -3.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00066 | 170.8% | -0.1129% | -3.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00074 | 134.8% | -0.1000% | -3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00072 | 130.0% | 0.0940% | 2.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00079 | 112.4% | 0.0883% | 2.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00101 | -87.3% | -0.0881% | -2.6% | yes |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00087 | 92.6% | 0.0806% | 2.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00042 | 193.5% | -0.0804% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.17 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **25,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
