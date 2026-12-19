# r2_in61_gift_family_transfer__found

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; owners whose stake is worth >= 1% of the market cap at E - 1 only (founders, variant b).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.06 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.00 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -44799% / 43% / -18710% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.21 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0084 / 1.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.57% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.01 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | -0.19 | -0.18 |
| residual Sharpe after momentum and reversal | -0.06 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.03 |
| rank IC x 100 | -0.37 | -0.39 |
| IC t-stat | -2.21 | -2.64 |
| P&L t-stat, gross, unsmoothed | -0.61 | -0.60 |
| Sharpe, gross, best-net half-life | -0.01 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.17 |
| best-net half-life | 40 | 60 |
| style R² | 0.06 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.01 | **-0.06** | 0.09 | 0.00 | 0.02 |
| unsmoothed (h0) | -0.19 | -0.23 | 0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.13 | -0.03 | -0.02 | -0.02 | 0.15 | -0.02 | 0.13 | 0.01 | -0.07 | -0.14 | -0.10 | -0.15 | 0.14 | 0.06 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.19 | -1.00% | 0.43% | 3.4% |
| 2 | -0.51 | -0.31 | -1.23% | 0.34% | 2.7% |
| 5 | -0.65 | -0.46 | -1.59% | 0.32% | 2.5% |
| 10 | -0.43 | -0.23 | -1.05% | 0.31% | 2.5% |
| 20 | -0.37 | -0.17 | -0.92% | 0.32% | 2.5% |
| 40 | -0.21 | -0.01 | -0.57% | 0.34% | 2.7% |
| 60 | -0.21 | -0.01 | -0.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.36 | -0.33 | -0.32 | -0.35 | -0.33 | -0.32 | -0.33 | -0.32 | -0.38 | -0.44 | -0.45 | -0.46 | -0.47 | -0.46 | -0.43 | -0.43 | -0.45 | -0.49 | -0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | 0.46 | 0.19 | 0.71 | 0.36 | 0.46 | 0.19 |
| 2013 | -0.54 | -1.98 | -2.23 | -2.07 | -2.34 | -1.98 | -2.23 |
| 2014 | -0.18 | -0.79 | -1.02 | -0.33 | -0.65 | -0.79 | -1.02 |
| 2015 | -0.15 | -0.14 | -0.35 | 0.83 | 0.60 | -0.14 | -0.35 |
| 2016 | 0.51 | 1.20 | 0.97 | 0.26 | 0.02 | 1.20 | 0.97 |
| 2017 | -0.41 | 1.08 | 0.86 | 1.32 | 1.08 | 1.08 | 0.86 |
| 2018 | -0.17 | -1.54 | -1.73 | -1.15 | -1.39 | -1.54 | -1.73 |
| 2019 | -1.32 | -0.33 | -0.52 | -0.54 | -0.79 | -0.33 | -0.52 |
| 2020 | -0.07 | 1.74 | 1.56 | 0.90 | 0.67 | 1.74 | 1.56 |
| 2021 | -0.71 | -0.40 | -0.57 | -0.86 | -1.03 | -0.40 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.01

- Top 1% of name-days: -44799% of the gross P&L (43% of the absolute contributions); top 10 names: -18710%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against -0.01%).
- Against the market: long side 0.79% a year (Sharpe 0.28), short side -0.79% (Sharpe -0.63; positive = its names lagged the market); long share -70304%. Raw: long 8.38%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1254% | -0.18% | -0.10 | 0.28 |
| mid | 1329% | -0.19% | -0.12 | 0.28 |
| high | -2483% | 0.36% | 0.22 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.431% | -3010.9% | 782 |
| DKS@2004-01-02 | DKS | 0.336% | -2343.8% | 2153 |
| MUR@2004-01-02 | MUR | 0.318% | -2221.9% | 2153 |
| CINF@2004-01-02 | CINF | 0.296% | -2068.5% | 2153 |
| ODFL@2004-01-02 | ODFL | 0.249% | -1738.1% | 2153 |
| GPS@2004-01-02 | GPS | 0.247% | -1724.2% | 2153 |
| TRUP@2014-07-18 | TRUP | 0.220% | -1534.4% | 831 |
| FTSV@2018-06-28 |  | 0.212% | -1480.5% | 57 |
| GRMN@2004-01-02 | GRMN | 0.187% | -1303.0% | 2153 |
| POOL@2004-01-02 | POOL | 0.184% | -1284.8% | 2153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.02293 | 61.9% | 1.4194% | -992.7% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | 0.02136 | 36.4% | 0.7785% | -544.5% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | 0.02132 | -33.8% | -0.7196% | 503.3% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.01288 | 53.6% | 0.6907% | -483.1% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.01045 | -66.0% | -0.6894% | 482.2% |  |
| 2020-03-19 | KORS@2011-12-15 | CPRI | 0.01879 | 33.2% | 0.6245% | -436.8% |  |
| 2018-02-21 | TTS@2012-08-22 | TTS | 0.02210 | -26.9% | -0.5949% | 416.1% |  |
| 2020-03-16 | KORS@2011-12-15 | CPRI | 0.01915 | -30.7% | -0.5872% | 410.7% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01697 | -34.0% | -0.5768% | 403.4% |  |
| 2019-08-07 | COUP@2014-03-07 | QUOT | 0.01907 | -28.4% | -0.5412% | 378.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: -1033% of the gross P&L (46% of the absolute contributions); top 10 names: -328%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.28% against -0.43%).
- Against the market: long side -0.25% a year (Sharpe -0.10), short side -0.17% (Sharpe -0.16; positive = its names lagged the market); long share 60%. Raw: long 5.70%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | -0.70% | -0.48 | 0.18 |
| mid | -30% | 0.13% | 0.10 | 0.18 |
| high | -31% | 0.14% | 0.09 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MUR@2004-01-02 | MUR | 0.223% | -51.6% | 1371 |
| ARIA@2004-01-02 |  | -0.220% | 50.9% | 764 |
| QTWO@2014-03-20 | QTWO | 0.217% | -50.2% | 616 |
| FTSV@2018-06-28 |  | 0.192% | -44.4% | 55 |
| CINF@2004-01-02 | CINF | 0.189% | -43.7% | 1371 |
| DKS@2004-01-02 | DKS | 0.187% | -43.2% | 1371 |
| LTD@2004-01-02 |  | 0.170% | -39.4% | 1371 |
| POOL@2004-01-02 | POOL | 0.167% | -38.5% | 1371 |
| GRMN@2004-01-02 | GRMN | 0.147% | -34.0% | 1371 |
| ODFL@2004-01-02 | ODFL | 0.145% | -33.5% | 1371 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.02335 | -66.0% | -1.5410% | 35.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.02128 | 61.9% | 1.3175% | -30.5% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | 0.02367 | -40.7% | -0.9627% | 22.3% |  |
| 2014-08-15 | HANS@2004-01-02 | MNST | 0.02281 | 30.5% | 0.6953% | -16.1% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | 0.01901 | 36.4% | 0.6929% | -16.1% |  |
| 2020-03-18 | CLHB@2004-01-02 | CLH | 0.02001 | -33.5% | -0.6706% | 15.5% |  |
| 2020-03-18 | AIR@2004-01-02 | AIR | 0.01962 | -33.8% | -0.6622% | 15.3% |  |
| 2012-07-26 | TEX@2004-01-02 | TEX | 0.02086 | 29.2% | 0.6090% | -14.1% |  |
| 2018-02-21 | TTS@2012-08-22 | TTS | 0.02210 | -26.9% | -0.5950% | 13.8% |  |
| 2020-03-24 | GPS@2004-01-02 | GPS | 0.01889 | 29.5% | 0.5565% | -12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.31 | -0.20 | -0.57 |

## Trials

Trials in this window, every evaluation counted: **84,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
