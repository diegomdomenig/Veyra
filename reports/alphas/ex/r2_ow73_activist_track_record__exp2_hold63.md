# r2_ow73_activist_track_record__exp2_hold63

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; n >= 2, v, HOLD 63.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.00** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.00 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.00 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21443% / 52% / 6598% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 2.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0201 / -0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 4.8% |
| cost-model cost a year | 2.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / -0.26% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.00 | 0.04 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.09 | -0.09 |
| residual Sharpe after momentum and reversal | -0.00 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.03 |
| rank IC x 100 | 0.42 | 0.02 |
| IC t-stat | 2.21 | 0.13 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.28 |
| Sharpe, gross, best-net half-life | 0.00 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.00 | **-0.00** | -0.15 | 0.09 | 0.02 |
| unsmoothed (h0) | -0.09 | -0.06 | -0.15 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.13 | 0.06 | 0.00 | 0.04 | -0.11 | -0.07 | -0.06 | 0.05 | 0.05 | 0.08 | 0.10 | 0.10 | -0.04 | 0.04 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | -0.09 | -1.93% | 1.07% | 8.5% |
| 2 | -0.22 | -0.06 | -1.44% | 0.80% | 6.4% |
| 5 | -0.17 | -0.02 | -1.03% | 0.68% | 5.4% |
| 10 | -0.14 | 0.00 | -0.83% | 0.60% | 4.8% |
| 20 | -0.19 | -0.05 | -1.06% | 0.52% | 4.1% |
| 40 | -0.37 | -0.22 | -1.75% | 0.44% | 3.5% |
| 60 | -0.48 | -0.33 | -2.08% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.34 | 0.29 | 0.34 | 0.34 | 0.33 | 0.31 | 0.32 | 0.37 | 0.39 | 0.35 | 0.36 | 0.29 | 0.26 | 0.26 | 0.24 | 0.21 | 0.18 | 0.12 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.80 | 0.94 | 0.82 | 0.43 | 0.24 | 0.94 | 0.82 |
| 2013 | 1.15 | 0.17 | 0.02 | 0.12 | -0.12 | 0.17 | 0.02 |
| 2014 | 0.63 | -0.29 | -0.48 | -0.43 | -0.70 | -0.29 | -0.48 |
| 2015 | -0.03 | -0.28 | -0.49 | 0.55 | 0.26 | -0.28 | -0.49 |
| 2016 | -0.02 | 0.49 | 0.34 | 0.43 | 0.25 | 0.49 | 0.34 |
| 2017 | -0.16 | 0.88 | 0.73 | 1.06 | 0.82 | 0.88 | 0.73 |
| 2018 | -0.30 | -0.08 | -0.26 | 0.78 | 0.52 | -0.08 | -0.26 |
| 2019 | 1.41 | 0.90 | 0.77 | 0.34 | 0.14 | 0.90 | 0.77 |
| 2020 | -0.19 | -2.02 | -2.12 | -2.71 | -2.84 | -2.02 | -2.12 |
| 2021 | 0.97 | 0.31 | 0.14 | 0.74 | 0.50 | 0.31 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.00

- Top 1% of name-days: 21443% of the gross P&L (52% of the absolute contributions); top 10 names: 6598%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.02%).
- Against the market: long side 0.35% a year (Sharpe 0.06), short side -0.26% (Sharpe -0.12; positive = its names lagged the market); long share 400%. Raw: long 8.16%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2802% | -0.66% | -0.18 | 0.28 |
| mid | -3% | -0.00% | -0.00 | 0.37 |
| high | 2905% | 0.69% | 0.21 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.621% | 2621.6% | 2517 |
| REZI@2018-10-29 | REZI | -0.505% | -2131.6% | 103 |
| SWIR@2004-01-02 | SWIR | 0.421% | 1775.1% | 1887 |
| AMHC@2004-01-02 | TVTY | -0.414% | -1748.0% | 2517 |
| CLDR@2017-04-28 |  | 0.371% | 1565.6% | 883 |
| ALKS@2004-01-02 | ALKS | 0.370% | 1561.9% | 2517 |
| CSTR@2004-01-02 |  | 0.353% | 1490.6% | 1196 |
| AOL@2009-12-10 |  | 0.346% | 1458.8% | 879 |
| OXY@2004-01-02 | OXY | 0.338% | 1424.9% | 2517 |
| CRZO@2004-01-02 |  | -0.336% | -1420.4% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.06577 | -45.5% | -2.9919% | -1264.5% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.06822 | 43.3% | 2.9555% | 1249.1% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | 0.06103 | 42.2% | 2.5767% | 1089.0% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | 0.07316 | 33.7% | 2.4654% | 1042.0% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | 0.08699 | 26.5% | 2.3039% | 973.7% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.05503 | -37.6% | -2.0690% | -874.4% |  |
| 2017-06-16 | WFMI@2004-01-02 | WFM | 0.06905 | 29.1% | 2.0092% | 849.2% |  |
| 2012-01-10 | WBMD@2005-09-29 | WBMD | 0.06707 | -28.5% | -1.9135% | -808.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.02557 | 71.6% | 1.8302% | 773.5% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | 0.06318 | -28.2% | -1.7801% | -752.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: -603% of the gross P&L (53% of the absolute contributions); top 10 names: 103%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.52% against -0.61%).
- Against the market: long side -1.30% a year (Sharpe -0.19), short side 0.75% (Sharpe 0.28; positive = its names lagged the market); long share 235%. Raw: long 6.51%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | -0.36% | -0.09 | 0.28 |
| mid | 173% | -1.05% | -0.18 | 0.37 |
| high | -133% | 0.81% | 0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRZO@2004-01-02 |  | -0.792% | 130.0% | 2013 |
| GCP@2016-02-04 | GCP | -0.556% | 91.3% | 1238 |
| NFLX@2004-01-02 | NFLX | 0.489% | -80.3% | 2517 |
| PRSP@2018-06-01 |  | -0.489% | 80.2% | 503 |
| AMHC@2004-01-02 | TVTY | -0.452% | 74.2% | 2517 |
| REZI@2018-10-29 | REZI | -0.437% | 71.7% | 103 |
| OXY@2004-01-02 | OXY | 0.424% | -69.7% | 2517 |
| FMI@2013-09-25 |  | 0.415% | -68.1% | 862 |
| CSTR@2004-01-02 |  | 0.403% | -66.2% | 1196 |
| CLDR@2017-04-28 |  | 0.363% | -59.6% | 883 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.08600 | 43.3% | 3.7257% | -61.2% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.13890 | 24.4% | 3.3841% | -55.6% |  |
| 2019-05-23 | CRZO@2004-01-02 | CRZO | 0.32258 | -9.7% | -3.1445% | 51.7% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | 0.08405 | 33.7% | 2.8321% | -46.5% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.05977 | -45.5% | -2.7186% | 44.7% |  |
| 2019-06-05 | CRZO@2004-01-02 | CRZO | 0.31690 | -7.3% | -2.3288% | 38.3% |  |
| 2013-01-24 | NFLX@2004-01-02 | NFLX | 0.05414 | 42.2% | 2.2860% | -37.6% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | 0.07928 | 26.5% | 2.0998% | -34.5% |  |
| 2020-07-15 | PRSP@2018-06-01 | PRSP | 0.42349 | 4.8% | 2.0466% | -33.6% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.05352 | -37.6% | -2.0121% | 33.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.33 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **65,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
