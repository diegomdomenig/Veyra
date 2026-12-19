# r2_in61_gift_family_transfer__grat

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; only transfers with a GRAT or annuity named (on the disposal or the matching acquisition).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.10** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.09 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.08 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3216% / 39% / 1002% |
| rank IC (1 session ahead), mean | -0.0090 |
| IC information ratio, annualised | -1.42 |
| IC t-stat (Newey-West, 10 lags) | -4.33 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0034 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.04 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.05 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | -0.01 | -0.08 |
| residual Sharpe after momentum and reversal | 0.09 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.10 |
| rank IC x 100 | -0.90 | -0.51 |
| IC t-stat | -4.33 | -3.19 |
| P&L t-stat, gross, unsmoothed | -0.04 | -0.24 |
| Sharpe, gross, best-net half-life | 0.10 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.13 |
| best-net half-life | 10 | 5 |
| style R² | 0.02 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.10 | **0.09** | -0.05 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.01 | -0.05 | -0.05 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.03 | -0.00 | -0.00 | -0.00 | 0.01 | -0.10 | -0.04 | -0.08 | -0.02 | 0.05 | 0.06 | 0.09 | -0.01 | -0.05 | 0.02 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | -0.01 | -0.74% | 0.51% | 4.0% |
| 2 | -0.22 | 0.06 | -0.47% | 0.38% | 3.0% |
| 5 | -0.18 | 0.08 | -0.37% | 0.33% | 2.6% |
| 10 | -0.16 | 0.10 | -0.33% | 0.31% | 2.5% |
| 20 | -0.20 | 0.05 | -0.42% | 0.29% | 2.3% |
| 40 | -0.26 | -0.01 | -0.53% | 0.28% | 2.2% |
| 60 | -0.29 | -0.03 | -0.58% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.90 | -0.91 | -0.91 | -0.88 | -0.91 | -0.95 | -0.96 | -0.96 | -0.96 | -0.96 | -0.95 | -0.94 | -0.91 | -0.93 | -0.96 | -0.95 | -0.96 | -0.92 | -0.95 | -0.97 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.82 | -0.44 | -0.68 | -0.19 | -0.47 | -0.44 | -0.68 |
| 2013 | -0.59 | -0.58 | -0.88 | -0.39 | -0.84 | -0.58 | -0.88 |
| 2014 | -2.07 | -0.19 | -0.48 | -0.01 | -0.39 | -0.19 | -0.48 |
| 2015 | -1.27 | 1.13 | 0.90 | 0.58 | 0.31 | 1.13 | 0.90 |
| 2016 | 0.34 | 0.28 | 0.03 | 0.21 | -0.15 | 0.28 | 0.03 |
| 2017 | -0.92 | 0.87 | 0.60 | 0.03 | -0.49 | 0.87 | 0.60 |
| 2018 | -0.26 | -1.98 | -2.24 | -1.89 | -2.26 | -1.98 | -2.24 |
| 2019 | -1.52 | 0.27 | 0.01 | -0.12 | -0.45 | 0.27 | 0.01 |
| 2020 | -1.26 | 1.15 | 0.93 | 1.07 | 0.82 | 1.15 | 0.93 |
| 2021 | -0.90 | 0.44 | 0.15 | 0.36 | 0.00 | 0.44 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.10

- Top 1% of name-days: 3216% of the gross P&L (39% of the absolute contributions); top 10 names: 1002%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.17% against 0.20%).
- Against the market: long side 0.61% a year (Sharpe 0.25), short side -0.39% (Sharpe -0.25; positive = its names lagged the market); long share 277%. Raw: long 8.23%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 0.23% | 0.19 | 0.17 |
| mid | -126% | -0.25% | -0.15 | 0.21 |
| high | 112% | 0.22% | 0.12 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DKS@2004-01-02 | DKS | 0.279% | 140.8% | 2158 |
| ORLY@2004-01-02 | ORLY | 0.226% | 114.3% | 2158 |
| TSS@2004-01-02 | TSS | 0.212% | 106.9% | 1766 |
| FB@2012-05-18 | FB | 0.196% | 98.8% | 1862 |
| CINF@2004-01-02 | CINF | 0.182% | 92.1% | 2158 |
| PNK@2004-01-02 |  | 0.182% | 91.7% | 1557 |
| MOS@2004-10-25 | MOS | 0.181% | 91.4% | 2158 |
| FTSV@2018-06-28 |  | 0.180% | 91.1% | 53 |
| MOT@2004-01-02 | MSI | 0.175% | 88.3% | 2158 |
| ETSY@2015-04-16 | ETSY | 0.171% | 86.6% | 1254 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01969 | 61.9% | 1.2189% | 61.6% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.01873 | -33.6% | -0.6287% | -31.8% |  |
| 2012-07-31 | AH@2010-05-20 | AH | 0.01746 | 35.7% | 0.6226% | 31.5% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01816 | -34.0% | -0.6170% | -31.2% |  |
| 2020-03-19 | EXAS@2004-01-02 | EXAS | 0.01850 | 32.5% | 0.6008% | 30.4% |  |
| 2020-03-19 | KORS@2011-12-15 | CPRI | 0.01689 | 33.2% | 0.5615% | 28.4% |  |
| 2020-03-18 | MOS@2004-10-25 | MOS | 0.01944 | -27.5% | -0.5349% | -27.0% |  |
| 2020-03-16 | KORS@2011-12-15 | CPRI | 0.01705 | -30.7% | -0.5227% | -26.4% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | 0.01371 | 37.9% | 0.5200% | 26.3% |  |
| 2012-04-25 | AH@2010-05-20 | AH | 0.01230 | -41.9% | -0.5147% | -26.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: -22082% of the gross P&L (40% of the absolute contributions); top 10 names: -6747%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.04% against -0.03%).
- Against the market: long side 0.20% a year (Sharpe 0.08), short side -0.20% (Sharpe -0.13; positive = its names lagged the market); long share -2614%. Raw: long 8.11%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -635% | 0.18% | 0.16 | 0.16 |
| mid | 250% | -0.07% | -0.05 | 0.20 |
| high | 485% | -0.14% | -0.07 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DKS@2004-01-02 | DKS | 0.235% | -816.5% | 2058 |
| ORLY@2004-01-02 | ORLY | 0.216% | -750.0% | 2058 |
| FB@2012-05-18 | FB | 0.212% | -735.0% | 1782 |
| TSS@2004-01-02 | TSS | 0.205% | -709.4% | 1686 |
| PNK@2004-01-02 |  | 0.191% | -663.1% | 1497 |
| ETSY@2015-04-16 | ETSY | 0.189% | -656.8% | 1195 |
| CINF@2004-01-02 | CINF | 0.183% | -633.2% | 2058 |
| MOT@2004-01-02 | MSI | 0.179% | -621.4% | 2058 |
| FTSV@2018-06-28 |  | 0.179% | -621.0% | 53 |
| IDXX@2004-01-02 | IDXX | 0.156% | -540.2% | 2058 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01956 | 61.9% | 1.2112% | -420.6% |  |
| 2012-07-31 | AH@2010-05-20 | AH | 0.01945 | 35.7% | 0.6936% | -240.9% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.01902 | -34.0% | -0.6464% | 224.5% |  |
| 2020-03-18 | CLHB@2004-01-02 | CLH | 0.01894 | -33.5% | -0.6348% | 220.4% |  |
| 2016-11-03 | FIT@2015-06-18 | FIT | 0.01878 | -33.6% | -0.6303% | 218.9% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | 0.01617 | 37.9% | 0.6130% | -212.9% |  |
| 2020-03-19 | EXAS@2004-01-02 | EXAS | 0.01826 | 32.5% | 0.5930% | -205.9% |  |
| 2020-03-19 | KORS@2011-12-15 | CPRI | 0.01633 | 33.2% | 0.5429% | -188.5% |  |
| 2017-10-23 | AIMT@2015-08-06 | AIMT | 0.01872 | 28.4% | 0.5311% | -184.4% |  |
| 2014-08-15 | HANS@2004-01-02 | MNST | 0.01741 | 30.5% | 0.5306% | -184.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.81 | -0.79 | -0.86 |

## Trials

Trials in this window, every evaluation counted: **86,060**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
