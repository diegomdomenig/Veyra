# r2_nw39_channel_reaction_drift__ctrl_foc

Control (all news): +z[k] on every FOC non-LIST article of any channel with |z[k]| >= 0.5, decayed over rows k+1 .. k+10.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.30** |
| Sharpe, gross, unsmoothed | -0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.17 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -182% / 14% / 17% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / -0.07% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.16 | -0.10 |
| residual Sharpe after momentum and reversal | 0.17 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.32 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 1.62 | 1.47 |
| P&L t-stat, gross, unsmoothed | -0.45 | -0.28 |
| Sharpe, gross, best-net half-life | 0.30 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.30 | **0.17** | 0.38 | -0.07 | 0.61 |
| unsmoothed (h0) | -0.16 | 0.40 | 0.08 | -0.49 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.26 | 0.09 | 0.08 | -0.04 | -0.13 | 0.71 | 0.08 | 0.27 | 0.26 | -0.33 | -0.32 | -0.23 | -0.25 | 0.24 | 0.62 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.31 | -0.16 | -6.55% | 5.86% | 46.5% |
| 2 | -1.57 | -0.05 | -3.63% | 3.25% | 25.8% |
| 5 | -1.22 | -0.03 | -2.44% | 2.13% | 16.9% |
| 10 | -0.91 | -0.00 | -1.71% | 1.45% | 11.5% |
| 20 | -0.54 | 0.11 | -1.04% | 0.99% | 7.8% |
| 40 | -0.22 | 0.25 | -0.45% | 0.72% | 5.7% |
| 60 | -0.10 | 0.30 | -0.22% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.13 | 0.11 | 0.10 | 0.08 | 0.13 | 0.18 | 0.18 | 0.18 | 0.20 | 0.10 | 0.03 | 0.06 | 0.06 | 0.04 | 0.06 | 0.05 | 0.04 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | -0.42 | -0.90 | -1.78 | -4.88 | -0.42 | -0.90 |
| 2013 | 0.36 | 1.59 | 1.02 | 2.45 | -1.11 | 1.59 | 1.02 |
| 2014 | 0.04 | 1.10 | 0.59 | 2.17 | -1.13 | 1.10 | 0.59 |
| 2015 | 0.46 | 1.37 | 0.96 | 0.95 | -1.45 | 1.37 | 0.96 |
| 2016 | -0.06 | -1.23 | -1.70 | -0.60 | -3.17 | -1.23 | -1.70 |
| 2017 | 0.00 | 1.81 | 1.34 | 0.85 | -2.10 | 1.81 | 1.34 |
| 2018 | 0.22 | 0.56 | 0.13 | -1.24 | -3.89 | 0.56 | 0.13 |
| 2019 | 0.17 | -0.46 | -0.91 | -0.41 | -2.92 | -0.46 | -0.91 |
| 2020 | -0.20 | -0.91 | -1.17 | -1.68 | -2.75 | -0.91 | -1.17 |
| 2021 | 0.20 | 1.18 | 0.80 | 0.66 | -1.54 | 1.18 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.30

- Top 1% of name-days: -182% of the gross P&L (14% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.62% against 0.66%).
- Against the market: long side 0.74% a year (Sharpe 0.52), short side -0.07% (Sharpe -0.06; positive = its names lagged the market); long share 111%. Raw: long 8.60%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.38% | 0.40 | 0.32 |
| mid | 41% | 0.27% | 0.27 | 0.34 |
| high | 2% | 0.01% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.080% | -12.2% | 1951 |
| GPAC@2015-10-29 | PRPL | -0.069% | -10.6% | 442 |
| NVAX@2004-01-02 | NVAX | 0.060% | 9.1% | 968 |
| GME@2004-01-02 | GME | 0.045% | 6.8% | 2267 |
| APPY@2007-08-28 | RIOT | 0.044% | 6.7% | 439 |
| PRTA@2012-12-21 | PRTA | 0.040% | 6.0% | 1893 |
| SPWRA@2008-09-30 | SPWR | -0.038% | -5.8% | 2325 |
| SOLR@2008-07-24 |  | 0.038% | 5.7% | 502 |
| IMMU@2004-01-02 |  | 0.037% | 5.6% | 926 |
| MGPI@2004-01-02 | MGPI | 0.037% | 5.6% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00226 | 295.4% | -0.6681% | -10.2% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01718 | -21.1% | 0.3617% | 5.5% |  |
| 2020-03-16 | SGRY@2015-10-01 | SGRY | -0.00680 | -26.8% | 0.1818% | 2.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00197 | -91.8% | -0.1808% | -2.8% | yes |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00637 | 26.0% | -0.1655% | -2.5% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | 0.00712 | -22.9% | -0.1630% | -2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00108 | 146.0% | 0.1576% | 2.4% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00222 | -68.8% | 0.1530% | 2.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00185 | -81.2% | 0.1501% | 2.3% | yes |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00177 | -84.5% | 0.1495% | 2.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.16

- Top 1% of name-days: 147% of the gross P&L (15% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.32% against -0.45%).
- Against the market: long side 0.08% a year (Sharpe 0.04), short side -0.52% (Sharpe -0.25; positive = its names lagged the market); long share -18%. Raw: long 7.96%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 147% | -0.66% | -0.48 | 0.26 |
| mid | -6% | 0.03% | 0.02 | 0.32 |
| high | -41% | 0.18% | 0.12 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.101% | -22.6% | 217 |
| HRTX@2014-01-23 | HRTX | -0.083% | 18.7% | 617 |
| GIII@2004-01-02 | GIII | -0.075% | 16.7% | 644 |
| NKTR@2004-01-02 | NKTR | 0.072% | -16.2% | 934 |
| CCXI@2012-02-08 | CCXI | -0.072% | 16.2% | 189 |
| HTI@2004-11-01 | HALO | 0.068% | -15.2% | 951 |
| RECN@2004-01-02 | RGP | -0.065% | 14.5% | 429 |
| GCO@2004-01-02 | GCO | -0.061% | 13.7% | 765 |
| RRGB@2004-01-02 | RRGB | -0.060% | 13.6% | 858 |
| CLVS@2011-11-16 | CLVS | 0.060% | -13.5% | 888 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00495 | 96.0% | -0.4750% | 10.7% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00831 | 57.0% | 0.4736% | -10.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00532 | 87.0% | -0.4632% | 10.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00241 | 171.6% | -0.4140% | 9.3% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.00769 | -50.7% | -0.3900% | 8.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00477 | 73.9% | -0.3524% | 7.9% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | 0.00899 | -38.4% | -0.3450% | 7.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00278 | 112.4% | 0.3129% | -7.0% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | -0.00665 | 45.9% | -0.3053% | 6.9% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | 0.00527 | 55.9% | 0.2948% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.14 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **75,616**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
