# r2_in61_gift_family_transfer__v2m

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $2,000,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120 (variant c).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 482% / 32% / 101% |
| rank IC (1 session ahead), mean | -0.0071 |
| IC information ratio, annualised | -1.30 |
| IC t-stat (Newey-West, 10 lags) | -4.23 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / -0.36% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.46 |
| best-gross half-life | 0 | 40 |
| Sharpe, gross, unsmoothed | 0.59 | 0.43 |
| residual Sharpe after momentum and reversal | 0.54 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.54 |
| rank IC x 100 | -0.71 | -0.22 |
| IC t-stat | -4.23 | -1.88 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.35 |
| Sharpe, gross, best-net half-life | 0.59 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.54** | 0.04 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.59 | 0.54 | 0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | 0.05 | -0.00 | -0.00 | -0.05 | 0.10 | 0.05 | 0.09 | 0.05 | -0.08 | -0.07 | -0.06 | -0.08 | 0.08 | 0.03 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.16 | 0.59 | 0.29% | 0.52% | 4.1% |
| 2 | 0.18 | 0.55 | 0.32% | 0.40% | 3.2% |
| 5 | 0.17 | 0.52 | 0.30% | 0.36% | 2.9% |
| 10 | 0.18 | 0.51 | 0.31% | 0.33% | 2.6% |
| 20 | 0.21 | 0.54 | 0.35% | 0.30% | 2.4% |
| 40 | 0.25 | 0.58 | 0.40% | 0.27% | 2.2% |
| 60 | 0.26 | 0.59 | 0.40% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.71 | -0.69 | -0.70 | -0.72 | -0.73 | -0.74 | -0.73 | -0.75 | -0.73 | -0.73 | -0.73 | -0.73 | -0.74 | -0.74 | -0.76 | -0.78 | -0.79 | -0.79 | -0.81 | -0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.63 | 0.18 | 0.63 | 0.18 | 0.14 | -0.24 |
| 2013 | -0.40 | -0.20 | -0.71 | -0.20 | -0.71 | 0.22 | -0.21 |
| 2014 | -1.51 | 1.01 | 0.52 | 1.01 | 0.52 | -0.30 | -0.71 |
| 2015 | -0.99 | 0.08 | -0.34 | 0.08 | -0.34 | -0.18 | -0.48 |
| 2016 | 0.17 | -0.20 | -0.64 | -0.20 | -0.64 | 0.84 | 0.50 |
| 2017 | -1.05 | 0.88 | 0.45 | 0.88 | 0.45 | 0.63 | 0.29 |
| 2018 | -0.35 | -0.19 | -0.56 | -0.19 | -0.56 | -0.23 | -0.51 |
| 2019 | -1.02 | -0.46 | -0.89 | -0.46 | -0.89 | 0.78 | 0.45 |
| 2020 | -0.96 | 3.01 | 2.63 | 3.01 | 2.63 | 2.44 | 2.15 |
| 2021 | -0.65 | 0.76 | 0.33 | 0.76 | 0.33 | 0.65 | 0.32 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 482% of the gross P&L (32% of the absolute contributions); top 10 names: 101%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.13% against 1.06%).
- Against the market: long side 1.17% a year (Sharpe 0.53), short side -0.09% (Sharpe -0.07; positive = its names lagged the market); long share 109%. Raw: long 9.01%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.49% | 0.48 | 0.20 |
| mid | -24% | -0.25% | -0.20 | 0.27 |
| high | 78% | 0.82% | 0.58 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.204% | 19.3% | 2517 |
| FB@2012-05-18 | FB | 0.183% | 17.3% | 2162 |
| MNK@2013-07-01 | MNK | -0.165% | -15.6% | 1302 |
| ENPH@2012-03-30 | ENPH | 0.150% | 14.2% | 989 |
| ACAD@2004-05-27 | ACAD | 0.131% | 12.4% | 2245 |
| ANET@2014-06-06 | ANET | 0.130% | 12.3% | 1660 |
| GLUU@2007-03-22 |  | 0.115% | 10.8% | 880 |
| PNK@2004-01-02 |  | 0.110% | 10.4% | 1721 |
| AMZN@2004-01-02 | AMZN | 0.106% | 10.0% | 2517 |
| DKS@2004-01-02 | DKS | 0.103% | 9.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.01207 | 53.6% | 0.6475% | 6.1% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.00802 | -66.0% | -0.5295% | -5.0% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01302 | -38.1% | -0.4958% | -4.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00727 | 61.9% | 0.4501% | 4.3% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.00919 | 43.1% | 0.3964% | 3.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.00882 | -44.4% | -0.3920% | -3.7% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01352 | 28.4% | 0.3834% | 3.6% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.01085 | -33.6% | -0.3642% | -3.4% |  |
| 2017-12-06 | VRA@2010-10-21 | VRA | 0.01301 | 27.7% | 0.3598% | 3.4% |  |
| 2018-11-08 | DMN@2004-01-02 | PYX | 0.01240 | -27.7% | -0.3440% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.78 | -0.61 | -0.50 |

## Trials

Trials in this window, every evaluation counted: **85,024**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
