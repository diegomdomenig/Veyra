# r2_nw71_busy_day_distraction__h5

As main, decayed over 5 sessions.

Family NW, catalogue idea NW71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.16** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.14 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 22% / 82% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.06% / 0.42% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.02 |
| best-gross half-life | 60 | 2 |
| Sharpe, gross, unsmoothed | -0.21 | -0.07 |
| residual Sharpe after momentum and reversal | 0.14 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.00 |
| rank IC x 100 | 0.01 | 0.06 |
| IC t-stat | 0.33 | 1.35 |
| P&L t-stat, gross, unsmoothed | -0.65 | -0.24 |
| Sharpe, gross, best-net half-life | 0.16 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.16 | **0.14** | 0.16 | -0.07 | 0.13 |
| unsmoothed (h0) | -0.21 | 0.02 | 0.01 | -0.57 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | -0.04 | 0.10 | -0.06 | -0.04 | 0.31 | 0.11 | 0.10 | 0.16 | -0.11 | -0.11 | -0.06 | -0.05 | 0.09 | 0.15 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.65 | -0.21 | -11.83% | 10.10% | 80.1% |
| 2 | -1.05 | -0.03 | -5.17% | 4.78% | 37.9% |
| 5 | -0.84 | -0.03 | -3.11% | 2.76% | 21.9% |
| 10 | -0.73 | -0.07 | -2.16% | 1.71% | 13.6% |
| 20 | -0.56 | -0.02 | -1.36% | 1.06% | 8.4% |
| 40 | -0.31 | 0.13 | -0.70% | 0.73% | 5.8% |
| 60 | -0.24 | 0.16 | -0.52% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | -0.01 | -0.01 | 0.00 | -0.01 | -0.02 | 0.05 | -0.02 | -0.02 | -0.00 | -0.02 | 0.02 | -0.01 | -0.02 | -0.01 | 0.07 | -0.03 | -0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.21 | -0.31 | -0.35 | -2.05 | 0.21 | -0.31 |
| 2013 | -0.08 | 1.28 | 0.78 | 0.35 | -1.73 | 1.28 | 0.78 |
| 2014 | -0.10 | -0.57 | -1.05 | -1.49 | -3.56 | -0.57 | -1.05 |
| 2015 | -0.06 | -0.42 | -0.85 | -0.75 | -2.32 | -0.42 | -0.85 |
| 2016 | 0.01 | 0.35 | -0.09 | -1.03 | -2.42 | 0.35 | -0.09 |
| 2017 | -0.04 | 1.59 | 1.21 | 1.03 | -0.55 | 1.59 | 1.21 |
| 2018 | 0.05 | 0.81 | 0.40 | -1.82 | -3.33 | 0.81 | 0.40 |
| 2019 | -0.11 | 0.60 | 0.22 | -0.51 | -1.84 | 0.60 | 0.22 |
| 2020 | 0.24 | -1.29 | -1.62 | 1.30 | 0.30 | -1.29 | -1.62 |
| 2021 | 0.00 | -0.10 | -0.45 | 0.19 | -1.03 | -0.10 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.16

- Top 1% of name-days: -39% of the gross P&L (22% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.29% against 0.35%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 0.42% (Sharpe 0.20; positive = its names lagged the market); long share -17%. Raw: long 7.80%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 191% | 0.67% | 0.56 | 0.27 |
| mid | 52% | 0.18% | 0.13 | 0.33 |
| high | -143% | -0.50% | -0.43 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DVAX@2004-02-19 | DVAX | 0.143% | 40.5% | 915 |
| VRX@2004-01-02 | BHC | 0.114% | 32.6% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.107% | -30.4% | 1847 |
| MNK@2013-07-01 | MNK | 0.102% | 29.1% | 1257 |
| IMMU@2004-01-02 |  | 0.102% | 29.0% | 909 |
| ITCI@2014-01-31 | ITCI | -0.094% | -26.6% | 1584 |
| CPRX@2006-11-08 | CPRX | 0.090% | 25.6% | 35 |
| ADPT@2014-06-25 | ADPT | 0.087% | 24.7% | 420 |
| GRWG@2019-12-02 | GRWG | -0.078% | -22.3% | 266 |
| FCEL@2004-01-02 | FCEL | -0.071% | -20.2% | 271 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-03 | ERII@2008-07-02 | ERII | -0.04074 | -22.6% | 0.9188% | 26.2% |  |
| 2019-09-23 | CPRX@2006-11-08 | CPRX | -0.04294 | -16.8% | 0.7199% | 20.5% |  |
| 2017-08-07 | DVAX@2004-02-19 | DVAX | 0.06211 | 11.2% | 0.6943% | 19.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00224 | 295.4% | -0.6615% | -18.8% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.01944 | -30.0% | -0.5828% | -16.6% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00899 | 64.4% | 0.5785% | 16.5% |  |
| 2020-04-06 | MX@2011-03-11 | MX | 0.07506 | 6.8% | 0.5082% | 14.5% |  |
| 2017-08-02 | DVAX@2004-02-19 | DVAX | 0.08818 | 5.6% | 0.4931% | 14.0% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | 0.01748 | 27.4% | 0.4790% | 13.6% |  |
| 2017-08-03 | DVAX@2004-02-19 | DVAX | 0.07749 | 5.9% | 0.4587% | 13.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.21

- Top 1% of name-days: 196% of the gross P&L (17% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -1.01% against -1.48%).
- Against the market: long side -2.19% a year (Sharpe -0.39), short side 0.72% (Sharpe 0.13; positive = its names lagged the market); long share 149%. Raw: long 5.80%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -74% | 1.09% | 0.27 | 0.24 |
| mid | -28% | 0.41% | 0.08 | 0.30 |
| high | 201% | -2.99% | -0.74 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.726% | -48.9% | 56 |
| AVII@2004-01-02 | SRPT | -0.602% | 40.6% | 366 |
| ZFGN@2014-06-19 | ZFGN | -0.394% | 26.6% | 23 |
| INSY@2013-05-02 | INSY | 0.334% | -22.5% | 234 |
| TSLA@2010-06-29 | TSLA | 0.303% | -20.4% | 899 |
| RDUS@2014-06-06 | RDUS | 0.303% | -20.4% | 143 |
| VVUS@2004-01-02 | VVUS | -0.303% | 20.4% | 133 |
| CCXI@2012-02-08 | CCXI | 0.297% | -20.0% | 33 |
| PTIE@2004-01-02 | SAVA | -0.269% | 18.1% | 31 |
| NKTR@2004-01-02 | NKTR | 0.264% | -17.8% | 208 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.06886 | 57.0% | 3.9249% | -26.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.04284 | 77.5% | -3.3213% | 22.4% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.05988 | -50.7% | -3.0367% | 20.5% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.04501 | -61.9% | 2.7885% | -18.8% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03749 | 73.9% | -2.7688% | 18.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.03721 | 57.0% | -2.1203% | 14.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.03976 | -51.9% | -2.0616% | 13.9% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.06641 | -29.3% | -1.9457% | 13.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.02261 | 83.4% | 1.8859% | -12.7% |  |
| 2019-08-02 | FLR@2004-01-02 | FLR | 0.06975 | -26.7% | -1.8594% | 12.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | -0.03 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **81,307**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
