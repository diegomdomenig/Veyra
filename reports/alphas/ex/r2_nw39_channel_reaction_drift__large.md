# r2_nw39_channel_reaction_drift__large

Composite, large half only (the complement of variant e).

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / 0.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2% / 24% / -30% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / 0.35% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | 0.06 |
| residual Sharpe after momentum and reversal | 0.14 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.27 |
| rank IC x 100 | 0.09 | 0.04 |
| IC t-stat | 2.12 | 0.92 |
| P&L t-stat, gross, unsmoothed | -0.26 | 0.21 |
| Sharpe, gross, best-net half-life | 0.20 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.14** | 0.12 | -0.02 | 0.06 |
| unsmoothed (h0) | -0.08 | 0.04 | 0.07 | -0.27 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | 0.04 | 0.02 | 0.02 | 0.01 | 0.22 | 0.01 | 0.13 | -0.01 | -0.15 | -0.11 | -0.13 | -0.08 | 0.11 | 0.07 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | -0.08 | -6.94% | 6.25% | 49.6% |
| 2 | -0.90 | -0.07 | -3.95% | 3.41% | 27.1% |
| 5 | -0.76 | -0.06 | -2.67% | 2.22% | 17.6% |
| 10 | -0.64 | -0.04 | -1.87% | 1.49% | 11.9% |
| 20 | -0.56 | -0.06 | -1.39% | 0.99% | 7.8% |
| 40 | -0.33 | 0.09 | -0.73% | 0.69% | 5.5% |
| 60 | -0.19 | 0.20 | -0.41% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.06 | 0.07 | 0.06 | 0.05 | -0.01 | 0.02 | 0.02 | -0.01 | 0.00 | -0.01 | 0.02 | 0.01 | 0.06 | 0.03 | 0.03 | 0.03 | 0.05 | 0.09 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.48 | 0.02 | -1.09 | -2.94 | 0.48 | 0.02 |
| 2013 | 0.12 | -0.38 | -0.91 | 0.16 | -1.55 | -0.38 | -0.91 |
| 2014 | 0.12 | -0.83 | -1.28 | -0.88 | -2.71 | -0.83 | -1.28 |
| 2015 | 0.14 | 1.83 | 1.43 | 0.83 | -0.44 | 1.83 | 1.43 |
| 2016 | 0.17 | -1.78 | -2.20 | -0.68 | -2.09 | -1.78 | -2.20 |
| 2017 | 0.21 | 0.91 | 0.44 | -0.07 | -1.46 | 0.91 | 0.44 |
| 2018 | 0.04 | 0.99 | 0.60 | -0.16 | -1.34 | 0.99 | 0.60 |
| 2019 | 0.02 | -0.85 | -1.23 | -1.44 | -2.54 | -0.85 | -1.23 |
| 2020 | 0.02 | 0.66 | 0.34 | 0.60 | -0.11 | 0.66 | 0.34 |
| 2021 | 0.04 | 0.42 | 0.09 | 0.97 | -0.19 | 0.42 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: -2% of the gross P&L (24% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.32% against 0.43%).
- Against the market: long side 0.05% a year (Sharpe 0.02), short side 0.35% (Sharpe 0.14; positive = its names lagged the market); long share 11%. Raw: long 7.92%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.06% | 0.08 | 0.05 |
| mid | 99% | 0.43% | 0.37 | 0.25 |
| high | -13% | -0.06% | -0.03 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.199% | -46.2% | 2517 |
| MOXC@2016-11-15 | MOXC | -0.189% | -43.7% | 85 |
| IPOC@2020-06-12 | CLOV | 0.138% | 32.1% | 128 |
| IMMU@2004-01-02 |  | 0.128% | 29.6% | 926 |
| BYND@2019-05-02 | BYND | 0.125% | 29.0% | 421 |
| SNAP@2017-03-02 | SNAP | -0.124% | -28.8% | 945 |
| NVAX@2004-01-02 | NVAX | -0.118% | -27.3% | 924 |
| REGN@2004-01-02 | REGN | 0.113% | 26.3% | 2517 |
| AMD@2004-01-02 | AMD | -0.112% | -25.9% | 1517 |
| ROKU@2017-09-28 | ROKU | 0.109% | 25.2% | 791 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02272 | -35.6% | -0.8096% | -18.8% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | 0.03102 | 26.0% | 0.8068% | 18.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00678 | 98.0% | 0.6640% | 15.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00861 | 74.6% | -0.6423% | -14.9% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.02356 | -24.7% | -0.5826% | -13.5% |  |
| 2016-11-03 | GBT@2015-08-12 | GBT | 0.04106 | -14.2% | -0.5816% | -13.5% |  |
| 2020-12-28 | VTIQ@2018-06-11 | NKLA | -0.02879 | 19.3% | -0.5560% | -12.9% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.02027 | 27.4% | 0.5554% | 12.9% |  |
| 2020-02-06 | PRNB@2018-09-14 | PRNB | 0.03659 | 14.2% | 0.5188% | 12.0% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00740 | 70.0% | 0.5182% | 12.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 322% of the gross P&L (15% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against -0.43%).
- Against the market: long side -0.81% a year (Sharpe -0.16), short side 0.33% (Sharpe 0.07; positive = its names lagged the market); long share 168%. Raw: long 7.08%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -105% | 0.45% | 0.35 | 0.03 |
| mid | -67% | 0.29% | 0.11 | 0.20 |
| high | 272% | -1.17% | -0.26 | 0.77 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.383% | -88.5% | 1901 |
| PCG@2004-01-02 | PCG | -0.378% | 87.5% | 503 |
| SNAP@2017-03-02 | SNAP | -0.347% | 80.3% | 219 |
| NTNX@2016-09-30 | NTNX | -0.231% | 53.4% | 108 |
| TWTR@2013-11-07 | TWTR | 0.229% | -52.9% | 834 |
| AER@2006-11-21 | AER | 0.228% | -52.8% | 100 |
| VRX@2004-01-02 | BHC | 0.221% | -51.2% | 742 |
| NVAX@2004-01-02 | NVAX | -0.204% | 47.1% | 265 |
| RARE@2014-01-31 | RARE | 0.192% | -44.4% | 249 |
| SHOP@2015-05-21 | SHOP | -0.186% | 43.0% | 242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-18 | I@2013-04-18 | I | 0.08079 | -40.1% | -3.2414% | 75.1% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.03656 | 55.9% | -2.0445% | 47.3% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.03969 | 48.9% | 1.9401% | -44.9% |  |
| 2019-06-03 | CY@2004-01-02 | CY | -0.06839 | 23.8% | -1.6310% | 37.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02087 | 74.6% | -1.5571% | 36.1% |  |
| 2018-11-16 | PCG@2004-01-02 | PCG | -0.04036 | 37.5% | -1.5153% | 35.1% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.02816 | -51.9% | -1.4599% | 33.8% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.03389 | 39.7% | -1.3467% | 31.2% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.04256 | -29.3% | -1.2472% | 28.9% |  |
| 2020-12-28 | VTIQ@2018-06-11 | NKLA | -0.06292 | 19.3% | -1.2149% | 28.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.10 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **76,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
