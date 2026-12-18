# r2_nw19_news_day_momentum__mid_share

Main among names whose share of news days in the window is 10-40% (the catalogue's prediction), gated.

Family NW, catalogue idea NW19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.59** |
| Sharpe, gross, unsmoothed | -0.74 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.54 / -0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.68 / -0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 26% / -36% |
| rank IC (1 session ahead), mean | -0.0023 |
| IC information ratio, annualised | -1.63 |
| IC t-stat (Newey-West, 10 lags) | -5.10 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0072 / -6.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -2.56% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.52% / -1.37% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.59 | -0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.74 | -0.64 |
| residual Sharpe after momentum and reversal | -0.54 | -0.53 |
| Sharpe, gross, returns clipped at ±30% | -0.68 | -0.54 |
| rank IC x 100 | -0.23 | -0.32 |
| IC t-stat | -5.10 | -5.65 |
| P&L t-stat, gross, unsmoothed | -2.31 | -1.82 |
| Sharpe, gross, best-net half-life | -0.59 | -0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.54 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.59 | **-0.54** | -0.16 | 0.03 | 0.05 |
| unsmoothed (h0) | -0.74 | -0.68 | -0.16 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.05 | 0.13 | -0.04 | 0.02 | 0.21 | -0.18 | -0.01 | -0.14 | -0.12 | 0.13 | 0.07 | -0.01 | 0.02 | -0.04 | 0.12 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | -0.74 | -4.47% | 1.40% | 11.1% |
| 2 | -1.04 | -0.77 | -3.87% | 0.76% | 6.0% |
| 5 | -0.99 | -0.76 | -3.61% | 0.59% | 4.7% |
| 10 | -0.92 | -0.72 | -3.31% | 0.49% | 3.9% |
| 20 | -0.85 | -0.66 | -2.97% | 0.43% | 3.4% |
| 40 | -0.80 | -0.61 | -2.69% | 0.38% | 3.0% |
| 60 | -0.77 | -0.59 | -2.56% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.23 | -0.24 | -0.23 | -0.24 | -0.23 | -0.25 | -0.24 | -0.23 | -0.21 | -0.21 | -0.23 | -0.21 | -0.21 | -0.22 | -0.23 | -0.20 | -0.22 | -0.21 | -0.23 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -1.74 | -1.97 | -1.17 | -1.73 | -1.74 | -1.97 |
| 2013 | -0.40 | -1.62 | -1.85 | -1.32 | -1.92 | -1.62 | -1.85 |
| 2014 | -0.17 | 0.59 | 0.32 | -0.69 | -1.37 | 0.59 | 0.32 |
| 2015 | -0.12 | -1.80 | -2.00 | -2.10 | -2.63 | -1.80 | -2.00 |
| 2016 | -0.35 | -0.96 | -1.14 | -1.31 | -1.72 | -0.96 | -1.14 |
| 2017 | -0.20 | -1.59 | -1.81 | -2.64 | -3.19 | -1.59 | -1.81 |
| 2018 | -0.14 | -0.22 | -0.40 | -1.01 | -1.39 | -0.22 | -0.40 |
| 2019 | -0.10 | -0.42 | -0.61 | -0.76 | -1.20 | -0.42 | -0.61 |
| 2020 | -0.24 | 1.00 | 0.81 | 1.62 | 1.20 | 1.00 | 0.81 |
| 2021 | -0.34 | -0.31 | -0.44 | 0.04 | -0.24 | -0.31 | -0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.59

- Top 1% of name-days: -38% of the gross P&L (26% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe -0.68 (return a year -2.13% against -1.95%).
- Against the market: long side -0.52% a year (Sharpe -0.14), short side -1.37% (Sharpe -0.42; positive = its names lagged the market); long share 27%. Raw: long 7.28%, short -9.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | -0.87% | -0.79 | 0.06 |
| mid | 26% | -0.50% | -0.28 | 0.20 |
| high | 30% | -0.58% | -0.22 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | -0.486% | 24.9% | 1407 |
| MNK@2013-07-01 | MNK | 0.324% | -16.6% | 1302 |
| NVAX@2004-01-02 | NVAX | 0.252% | -12.9% | 963 |
| AVII@2004-01-02 | SRPT | 0.238% | -12.2% | 2250 |
| AMD@2004-01-02 | AMD | 0.221% | -11.3% | 1532 |
| W@2014-10-02 | W | -0.211% | 10.8% | 1463 |
| BHVN@2017-05-04 | BHVN | -0.191% | 9.8% | 925 |
| MU@2004-01-02 | MU | 0.191% | -9.8% | 2517 |
| PINS@2019-04-18 | PINS | 0.190% | -9.8% | 442 |
| AMC@2013-12-18 | AMC | 0.179% | -9.2% | 1147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.01102 | 120.1% | -1.3239% | 6.8% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.01150 | -81.4% | 0.9360% | -4.8% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00868 | 98.0% | 0.8507% | -4.4% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.01469 | 51.9% | -0.7616% | 3.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.01083 | 68.1% | -0.7374% | 3.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00854 | -84.5% | 0.7221% | -3.7% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00710 | 95.2% | 0.6762% | -3.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00826 | 74.6% | -0.6159% | 3.2% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.01185 | 51.7% | -0.6128% | 3.1% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | -0.01016 | -54.2% | 0.5502% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.74

- Top 1% of name-days: -54% of the gross P&L (17% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe -0.90 (return a year -3.18% against -2.82%).
- Against the market: long side -1.29% a year (Sharpe -0.31), short side -1.44% (Sharpe -0.41; positive = its names lagged the market); long share 47%. Raw: long 6.48%, short -9.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | -1.23% | -0.98 | 0.05 |
| mid | 27% | -0.75% | -0.38 | 0.18 |
| high | 30% | -0.84% | -0.26 | 0.77 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | -0.407% | 14.4% | 1353 |
| MNK@2013-07-01 | MNK | 0.274% | -9.7% | 1216 |
| NVAX@2004-01-02 | NVAX | 0.259% | -9.2% | 864 |
| AMC@2013-12-18 | AMC | 0.258% | -9.2% | 782 |
| MU@2004-01-02 | MU | 0.257% | -9.1% | 2402 |
| JUNO@2014-12-19 |  | -0.246% | 8.7% | 564 |
| FSLR@2006-11-17 | FSLR | 0.200% | -7.1% | 2014 |
| VRX@2004-01-02 | BHC | 0.193% | -6.8% | 1995 |
| OSTK@2004-01-02 | OSTK | -0.188% | 6.7% | 948 |
| GME@2004-01-02 | GME | 0.174% | -6.2% | 1666 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.01351 | -81.4% | 1.0994% | -3.9% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01055 | 98.0% | 1.0335% | -3.7% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.01914 | 51.9% | -0.9926% | 3.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01097 | -84.5% | 0.9270% | -3.3% | yes |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.01354 | 66.3% | 0.8983% | -3.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00778 | 112.4% | -0.8746% | 3.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00917 | 95.2% | 0.8737% | -3.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00986 | 74.6% | -0.7351% | 2.6% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | 0.01187 | -61.6% | -0.7315% | 2.6% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | 0.01909 | 37.6% | 0.7184% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.26 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **70,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
