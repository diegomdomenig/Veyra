# r2_an57_bk_skill_rc__muted

As main on the changes the tape has not confirmed by 15:30 of k (sign(x) * z1530[k] < 0.66, AN1), DECAY 21.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.62 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.78 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 34% / 8% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 2.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 1.25% |
| daily turnover | 6.5% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 1.14% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.59 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.65 | 0.45 |
| residual Sharpe after momentum and reversal | 0.62 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.68 |
| rank IC x 100 | 0.08 | 0.12 |
| IC t-stat | 1.79 | 2.75 |
| P&L t-stat, gross, unsmoothed | 2.33 | 1.60 |
| Sharpe, gross, best-net half-life | 0.74 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.74 | **0.62** | 0.07 | 0.09 | 0.02 |
| unsmoothed (h0) | 0.65 | 0.57 | 0.08 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.16 | 0.09 | -0.03 | 0.03 | -0.03 | 0.11 | -0.15 | 0.04 | -0.09 | -0.06 | -0.04 | -0.08 | -0.01 | 0.03 | 0.08 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.65 | -0.41% | 3.76% | 29.8% |
| 2 | 0.05 | 0.55 | 0.23% | 2.28% | 18.1% |
| 5 | 0.18 | 0.60 | 0.78% | 1.62% | 12.9% |
| 10 | 0.30 | 0.68 | 1.15% | 1.17% | 9.3% |
| 20 | 0.40 | 0.74 | 1.25% | 0.82% | 6.5% |
| 40 | 0.38 | 0.70 | 1.01% | 0.59% | 4.7% |
| 60 | 0.32 | 0.63 | 0.77% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.04 | 0.03 | 0.03 | 0.05 | 0.05 | 0.04 | 0.03 | 0.07 | 0.10 | 0.11 | 0.08 | 0.05 | 0.06 | 0.04 | 0.05 | 0.03 | 0.02 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.49 | 0.19 | 0.52 | -0.17 | 0.49 | 0.19 |
| 2013 | 0.24 | 2.07 | 1.66 | 2.62 | 1.80 | 2.07 | 1.66 |
| 2014 | -0.05 | 1.06 | 0.67 | 0.78 | -0.01 | 1.06 | 0.67 |
| 2015 | 0.05 | 1.07 | 0.69 | 0.66 | -0.08 | 1.07 | 0.69 |
| 2016 | -0.01 | -0.52 | -0.87 | -0.43 | -1.19 | -0.52 | -0.87 |
| 2017 | 0.05 | 1.21 | 0.87 | 1.93 | 1.09 | 1.21 | 0.87 |
| 2018 | 0.19 | 1.10 | 0.72 | 0.56 | -0.22 | 1.10 | 0.72 |
| 2019 | 0.13 | 0.70 | 0.37 | -0.35 | -1.11 | 0.70 | 0.37 |
| 2020 | 0.01 | 0.14 | -0.15 | 0.71 | 0.10 | 0.14 | -0.15 |
| 2021 | 0.04 | 0.73 | 0.43 | 0.02 | -0.58 | 0.73 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.74

- Top 1% of name-days: 73% of the gross P&L (34% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.37% against 2.32%).
- Against the market: long side 1.17% a year (Sharpe 0.43), short side 1.14% (Sharpe 0.41; positive = its names lagged the market); long share 51%. Raw: long 9.04%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.52% | 0.39 | 0.12 |
| mid | 66% | 1.53% | 0.87 | 0.28 |
| high | 12% | 0.27% | 0.11 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.254% | -11.0% | 2114 |
| EXXI@2007-08-01 | EXXI | 0.188% | 8.1% | 53 |
| GME@2004-01-02 | GME | -0.163% | -7.1% | 1215 |
| ANR@2005-02-15 | ANR | 0.150% | 6.5% | 564 |
| ENPH@2012-03-30 | ENPH | -0.146% | -6.3% | 712 |
| SYRG@2011-07-27 | SRCI | 0.144% | 6.2% | 1091 |
| XEC@2004-01-02 |  | 0.138% | 5.9% | 2387 |
| TROX@2012-06-18 | TROX | 0.127% | 5.5% | 353 |
| F@2004-01-02 | F | -0.125% | -5.4% | 2273 |
| TNDM@2013-11-14 | TNDM | 0.125% | 5.4% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.01661 | 70.0% | 1.1635% | 5.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01104 | 97.6% | -1.0774% | -4.7% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01777 | -53.9% | -0.9574% | -4.1% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | 0.01303 | 60.5% | 0.7881% | 3.4% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01214 | 62.4% | 0.7569% | 3.3% |  |
| 2016-06-06 | MRTX@2013-07-15 | MRTX | 0.01613 | -44.4% | -0.7165% | -3.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00902 | 74.1% | 0.6691% | 2.9% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01179 | 55.5% | -0.6537% | -2.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.01460 | -44.4% | 0.6489% | 2.8% |  |
| 2014-10-09 | EXXI@2007-08-01 | EXXI | -0.02828 | -21.8% | 0.6163% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 2% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 3.98% against 3.60%).
- Against the market: long side 1.76% a year (Sharpe 0.38), short side 1.90% (Sharpe 0.41; positive = its names lagged the market); long share 48%. Raw: long 9.60%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.18% | 0.50 | 0.11 |
| mid | 44% | 1.60% | 0.45 | 0.28 |
| high | 23% | 0.82% | 0.19 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXXI@2007-08-01 | EXXI | 0.417% | 11.6% | 21 |
| APA@2004-01-02 | APA | -0.406% | -11.3% | 320 |
| BWLD@2004-01-02 | BWLD | -0.291% | -8.1% | 170 |
| OXY@2004-01-02 | OXY | -0.282% | -7.8% | 420 |
| OKE@2004-01-02 | OKE | -0.268% | -7.4% | 218 |
| RIG@2004-01-02 | RIG | 0.264% | 7.3% | 370 |
| EOG@2004-01-02 | EOG | 0.241% | 6.7% | 561 |
| PLAY@2014-10-10 | PLAY | -0.222% | -6.1% | 42 |
| ANR@2005-02-15 | ANR | 0.209% | 5.8% | 143 |
| JBX@2004-01-02 | JACK | 0.205% | 5.7% | 111 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.03011 | -66.0% | 1.9866% | 5.5% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.03362 | 54.5% | -1.8312% | -5.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.02342 | 76.6% | -1.7935% | -5.0% |  |
| 2012-06-29 | VCLK@2004-01-02 | VCLK | 0.10818 | 16.2% | 1.7570% | 4.9% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.03167 | -53.9% | -1.7059% | -4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01248 | 134.8% | -1.6829% | -4.7% |  |
| 2012-04-26 | PMTC@2004-01-02 | PMTC | -0.15049 | 10.2% | -1.5324% | -4.3% |  |
| 2015-12-23 | WLL@2004-01-02 | WLL | -0.08292 | 18.3% | -1.5203% | -4.2% |  |
| 2019-04-25 | VC@2011-01-10 | VC | 0.06247 | -23.5% | -1.4709% | -4.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01648 | -87.3% | 1.4395% | 4.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.13 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **93,585**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
