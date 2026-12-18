# r2_ea24_surp_carry_next_window__act_rx

EA24 DIAGNOSTIC (reads the future, not tradable): EA1's SZ held only in the session before the ACTUAL next release, so the position earns its first reaction only.

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.50 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.52 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.55 / -0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 16% / -6% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -1.68 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0151 / -2.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.39 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / -0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.38 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.50 | -0.75 |
| residual Sharpe after momentum and reversal | 0.52 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.44 |
| rank IC x 100 | -0.33 | -0.32 |
| IC t-stat | -2.51 | -2.37 |
| P&L t-stat, gross, unsmoothed | -1.74 | -2.42 |
| Sharpe, gross, best-net half-life | 0.53 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.55 | **0.52** | 0.13 | -0.04 | 0.14 |
| unsmoothed (h0) | -0.50 | -0.53 | -0.13 | 0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.13 | -0.04 | 0.06 | -0.02 | -0.02 | 0.30 | 0.07 | 0.16 | 0.06 | -0.19 | -0.19 | -0.04 | -0.16 | 0.11 | 0.14 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.04 | -0.50 | -10.94% | 5.65% | 44.9% |
| 2 | -0.73 | -0.22 | -3.55% | 2.38% | 18.9% |
| 5 | -0.74 | -0.24 | -2.81% | 1.79% | 14.2% |
| 10 | -1.00 | -0.45 | -3.17% | 1.61% | 12.8% |
| 20 | -0.53 | -0.08 | -1.40% | 1.00% | 8.0% |
| 40 | 0.18 | 0.55 | 0.30% | 0.39% | 3.1% |
| 60 | 0.19 | 0.53 | 0.31% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | 0.01 | -0.18 | 0.19 | 0.14 | 0.04 | -0.14 | 0.10 | 0.07 | -0.01 | 0.11 | 0.07 | 0.13 | 0.08 | 0.02 | 0.12 | -0.05 | 0.06 | 0.01 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.23 | 0.76 | 0.43 | 0.24 | -0.04 | 0.76 | 0.43 |
| 2014 | -0.54 | 1.46 | 0.94 | -0.47 | -1.02 | 1.57 | 1.06 |
| 2015 | -1.09 | 1.73 | 1.34 | -1.39 | -2.04 | 1.80 | 1.43 |
| 2016 | -0.36 | -0.67 | -1.09 | -1.20 | -1.78 | -0.67 | -1.08 |
| 2017 | -0.19 | 0.96 | 0.64 | -1.59 | -2.14 | 0.96 | 0.67 |
| 2018 | -0.68 | 0.93 | 0.53 | -1.55 | -2.24 | 0.98 | 0.63 |
| 2019 | -0.30 | -1.28 | -1.73 | 0.05 | -0.73 | -1.48 | -1.89 |
| 2020 | 0.34 | -0.30 | -0.68 | 0.24 | -0.24 | -0.44 | -0.81 |
| 2021 | 0.06 | 1.68 | 1.31 | 1.08 | 0.45 | 1.61 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.55

- Top 1% of name-days: -4% of the gross P&L (16% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.87% against 0.90%).
- Against the market: long side 1.30% a year (Sharpe 1.06), short side -0.39% (Sharpe -0.35; positive = its names lagged the market); long share 143%. Raw: long 6.98%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.61% | 0.59 | 0.27 |
| mid | 5% | 0.04% | 0.04 | 0.28 |
| high | 27% | 0.25% | 0.33 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATHN@2007-09-20 |  | -0.217% | -24.1% | 1350 |
| ALGN@2004-01-02 | ALGN | 0.140% | 15.5% | 2066 |
| STMP@2004-01-02 |  | 0.071% | 7.8% | 2019 |
| ILMN@2004-01-02 | ILMN | 0.063% | 7.0% | 2064 |
| OSUR@2004-01-02 | OSUR | 0.060% | 6.7% | 1175 |
| IMMU@2004-01-02 |  | -0.059% | -6.6% | 877 |
| LPSN@2004-01-02 | LPSN | -0.058% | -6.5% | 2052 |
| DVAX@2004-02-19 | DVAX | -0.057% | -6.3% | 999 |
| STAA@2004-01-02 | STAA | 0.055% | 6.1% | 861 |
| MNK@2013-07-01 | MNK | -0.055% | -6.1% | 1154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.07112 | 24.1% | -1.7106% | -19.0% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.05392 | 26.2% | 1.4147% | 15.7% |  |
| 2017-08-02 | LNTH@2015-06-25 | LNTH | 0.03291 | -16.9% | -0.5558% | -6.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00629 | 87.3% | 0.5487% | 6.1% |  |
| 2013-10-21 | ATHN@2007-09-20 | ATHN | -0.06376 | 7.1% | -0.4532% | -5.0% |  |
| 2013-10-22 | ILMN@2004-01-02 | ILMN | 0.04351 | 10.1% | 0.4412% | 4.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00213 | 193.5% | 0.4128% | 4.6% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.01433 | 27.4% | -0.3927% | -4.4% |  |
| 2013-10-18 | FTN@2004-01-02 | FHN | -0.09718 | -3.8% | 0.3653% | 4.1% |  |
| 2013-10-18 | PBCT@2007-05-14 | PBCT | 0.07434 | -4.6% | -0.3453% | -3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.50

- Top 1% of name-days: 74% of the gross P&L (15% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe -0.60 (return a year -5.93% against -5.23%).
- Against the market: long side 2.80% a year (Sharpe 0.34), short side -8.02% (Sharpe -1.02; positive = its names lagged the market); long share -54%. Raw: long 5.55%, short -10.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -1.85% | -0.25 | 0.08 |
| mid | -38% | 1.97% | 0.32 | 0.08 |
| high | 102% | -5.34% | -1.13 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.588% | 11.2% | 9 |
| IMMU@2004-01-02 | IMMU | -0.549% | 10.5% | 10 |
| ATNX@2017-06-14 | ATNX | 0.545% | -10.4% | 7 |
| WVE@2015-11-11 | WVE | -0.491% | 9.4% | 7 |
| SSYS@2004-01-02 | SSYS | -0.478% | 9.1% | 22 |
| RETA@2016-05-26 | RETA | 0.453% | -8.7% | 12 |
| CMTL@2004-01-02 | CMTL | -0.447% | 8.5% | 2 |
| CHRS@2014-11-06 | CHRS | -0.416% | 8.0% | 15 |
| ATHN@2007-09-20 | ATHN | -0.369% | 7.1% | 19 |
| MGNX@2013-10-10 | MGNX | 0.345% | -6.6% | 23 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-09 | AXSM@2015-11-19 | AXSM | 0.12578 | -46.5% | -5.8491% | 11.2% |  |
| 2020-11-09 | RETA@2016-05-26 | RETA | 0.17750 | 32.4% | 5.7561% | -11.0% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.09679 | -54.9% | 5.3115% | -10.2% |  |
| 2017-11-10 | IMMU@2004-01-02 | IMMU | -0.25004 | 18.8% | -4.6942% | 9.0% |  |
| 2020-03-05 | CMTL@2004-01-02 | CMTL | 0.23382 | -19.0% | -4.4330% | 8.5% |  |
| 2016-03-03 | SSYS@2004-01-02 | SSYS | -0.23521 | 17.4% | -4.0984% | 7.8% |  |
| 2018-03-09 | CHRS@2014-11-06 | CHRS | -0.12973 | 30.2% | -3.9205% | 7.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01680 | 230.9% | 3.8803% | -7.4% |  |
| 2020-05-11 | WVE@2015-11-11 | WVE | -0.13856 | 26.9% | -3.7203% | 7.1% |  |
| 2014-02-14 | CRAY@2004-01-02 | CRAY | -0.09057 | 39.0% | -3.5327% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.27 | 0.30 | -1.01 |

## Trials

Trials in this window, every evaluation counted: **62,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
