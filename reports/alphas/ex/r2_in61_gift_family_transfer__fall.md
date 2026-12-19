# r2_in61_gift_family_transfer__fall

IN61: stock moved to the family when it is cheap. Family transfer: a code G disposal by an officer or director (person) whose own nature names a GRAT or annuity, or with a G acquisition by the same owner in an indirect account named as a trust, GRAT, annuity, family member, LLC or partnership dated within 3 calendar days (counted from the later K of the pair); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = 1 per owner, score DEC(x, H) from the event's K, H = 120; only transfers after a fall (log return over the 126 sessions to E - 1 below 0: the stock is cheap).

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.58 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 476% / 36% / 112% |
| rank IC (1 session ahead), mean | -0.0060 |
| IC information ratio, annualised | -1.11 |
| IC t-stat (Newey-West, 10 lags) | -2.75 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0139 / 2.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / -0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.57 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 0.37 | 0.44 |
| residual Sharpe after momentum and reversal | 0.58 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.55 |
| rank IC x 100 | -0.60 | -0.29 |
| IC t-stat | -2.75 | -1.64 |
| P&L t-stat, gross, unsmoothed | 1.21 | 1.47 |
| Sharpe, gross, best-net half-life | 0.51 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.41 |
| best-net half-life | 20 | 10 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.58** | -0.10 | 0.02 | 0.04 |
| unsmoothed (h0) | 0.37 | 0.42 | -0.08 | 0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.06 | -0.03 | -0.02 | 0.01 | 0.08 | -0.17 | 0.02 | -0.05 | -0.01 | 0.04 | 0.07 | 0.08 | 0.01 | -0.03 | 0.05 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.37 | 0.22% | 0.43% | 3.4% |
| 2 | 0.14 | 0.35 | 0.29% | 0.33% | 2.6% |
| 5 | 0.20 | 0.41 | 0.44% | 0.31% | 2.5% |
| 10 | 0.25 | 0.45 | 0.56% | 0.29% | 2.3% |
| 20 | 0.32 | 0.51 | 0.73% | 0.28% | 2.2% |
| 40 | 0.31 | 0.51 | 0.75% | 0.29% | 2.3% |
| 60 | 0.31 | 0.52 | 0.74% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.60 | -0.57 | -0.50 | -0.56 | -0.52 | -0.60 | -0.63 | -0.65 | -0.62 | -0.57 | -0.58 | -0.57 | -0.59 | -0.53 | -0.57 | -0.54 | -0.52 | -0.56 | -0.54 | -0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.83 | 0.52 | 0.80 | 0.50 | 0.55 | 0.28 |
| 2013 | -0.55 | -0.51 | -0.78 | 0.37 | 0.08 | 0.44 | 0.21 |
| 2014 | -1.18 | 0.60 | 0.43 | 0.63 | 0.21 | 0.82 | 0.64 |
| 2015 | -0.54 | -0.40 | -0.57 | 0.20 | -0.01 | 0.76 | 0.60 |
| 2016 | -0.34 | 0.88 | 0.66 | 0.82 | 0.50 | 0.85 | 0.59 |
| 2017 | -2.01 | -0.73 | -0.98 | -2.05 | -2.27 | -2.33 | -2.53 |
| 2018 | 0.07 | 0.17 | -0.00 | 0.14 | -0.06 | 0.21 | 0.07 |
| 2019 | -1.07 | 0.99 | 0.75 | -1.27 | -1.55 | -0.04 | -0.27 |
| 2020 | -0.24 | 2.21 | 2.00 | 2.44 | 2.19 | 2.45 | 2.26 |
| 2021 | -2.89 | 0.58 | 0.39 | -0.18 | -0.44 | -0.28 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: 476% of the gross P&L (36% of the absolute contributions); top 10 names: 112%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.10% against 1.23%).
- Against the market: long side 1.39% a year (Sharpe 0.53), short side -0.14% (Sharpe -0.13; positive = its names lagged the market); long share 111%. Raw: long 8.10%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.58% | 0.44 | 0.19 |
| mid | 9% | 0.11% | 0.08 | 0.23 |
| high | 45% | 0.55% | 0.29 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.196% | 15.9% | 1944 |
| ETSY@2015-04-16 | ETSY | 0.187% | 15.2% | 1176 |
| FCNCA@2004-01-02 | FCNCA | 0.186% | 15.1% | 2130 |
| FTSV@2018-06-28 |  | 0.186% | 15.0% | 53 |
| GPS@2004-01-02 | GPS | 0.182% | 14.7% | 2130 |
| DKS@2004-01-02 | DKS | 0.179% | 14.5% | 2130 |
| MNK@2013-07-01 | MNK | -0.174% | -14.1% | 1170 |
| SCSS@2004-01-02 | SNBR | 0.152% | 12.3% | 2130 |
| ACAD@2004-05-27 | ACAD | 0.148% | 12.0% | 1858 |
| CASH@2005-01-12 | CASH | 0.141% | 11.4% | 955 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.02027 | 61.9% | 1.2547% | 10.2% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.02072 | 53.6% | 1.1112% | 9.0% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00950 | 79.9% | 0.7593% | 6.2% |  |
| 2015-11-10 | FTK@2005-07-27 | FTK | 0.01844 | -38.1% | -0.7022% | -5.7% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.01722 | 39.6% | 0.6822% | 5.5% |  |
| 2020-03-24 | W@2014-10-02 | W | 0.01549 | 42.8% | 0.6634% | 5.4% |  |
| 2015-07-23 | FTK@2005-07-27 | FTK | 0.01716 | 37.9% | 0.6507% | 5.3% |  |
| 2020-03-19 | EXAS@2004-01-02 | EXAS | 0.01826 | 32.5% | 0.5930% | 4.8% |  |
| 2020-03-18 | CPS@2013-10-17 | CPS | 0.01883 | -30.9% | -0.5819% | -4.7% |  |
| 2020-03-18 | MOS@2004-10-25 | MOS | 0.01990 | -27.5% | -0.5474% | -4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 431% of the gross P&L (42% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.74% against 0.78%).
- Against the market: long side 0.96% a year (Sharpe 0.40), short side -0.16% (Sharpe -0.14; positive = its names lagged the market); long share 120%. Raw: long 3.84%, short -3.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.10% | 0.08 | 0.13 |
| mid | 47% | 0.36% | 0.29 | 0.15 |
| high | 41% | 0.32% | 0.20 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.198% | -25.5% | 775 |
| FTSV@2018-06-28 |  | 0.181% | 23.3% | 53 |
| SCSS@2004-01-02 | SNBR | 0.145% | 18.7% | 1354 |
| DKS@2004-01-02 | DKS | 0.141% | 18.3% | 1354 |
| SPWRA@2008-09-30 | SPWR | 0.138% | 17.8% | 1194 |
| MNK@2013-07-01 | MNK | -0.127% | -16.4% | 766 |
| CONN@2004-01-02 | CONN | -0.120% | -15.4% | 1060 |
| FCNCA@2004-01-02 | FCNCA | 0.118% | 15.3% | 1354 |
| ETSY@2015-04-16 | ETSY | 0.118% | 15.3% | 715 |
| HQY@2014-07-31 | HQY | 0.109% | 14.1% | 775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.01979 | 61.9% | 1.2252% | 15.8% |  |
| 2018-09-20 | CRBP@2015-04-16 | CRBP | 0.01928 | 53.6% | 1.0336% | 13.4% |  |
| 2012-07-31 | AH@2010-05-20 | AH | 0.02276 | 35.7% | 0.8116% | 10.5% |  |
| 2012-10-01 | CRDN@2004-01-02 | CRDN | 0.01789 | 43.1% | 0.7718% | 10.0% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.01783 | -43.3% | -0.7716% | -10.0% |  |
| 2020-05-07 | TWLO@2016-06-23 | TWLO | 0.01505 | 39.6% | 0.5964% | 7.7% |  |
| 2017-03-15 | RUBI@2014-04-02 | RUBI | 0.02080 | -27.8% | -0.5777% | -7.5% |  |
| 2020-03-18 | CLHB@2004-01-02 | CLH | 0.01649 | -33.5% | -0.5526% | -7.1% |  |
| 2019-08-07 | COUP@2014-03-07 | QUOT | 0.01808 | -28.4% | -0.5129% | -6.6% |  |
| 2020-03-18 | CPS@2013-10-17 | CPS | 0.01641 | -30.9% | -0.5073% | -6.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.36 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **85,178**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
