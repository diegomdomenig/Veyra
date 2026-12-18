# r2_nw8_soft_news_reversal__noern

As main with no NARROW earnings article on k-1 either (soft days right after earnings carry the earnings drift).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.04 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.11 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 155% / 34% / -6% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.51 |
| IC t-stat (Newey-West, 10 lags) | -1.67 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0044 / -1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.50% |
| daily turnover | 5.5% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.11 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.10 | 0.08 |
| residual Sharpe after momentum and reversal | 0.04 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.09 |
| rank IC x 100 | -0.07 | -0.01 |
| IC t-stat | -1.67 | -0.25 |
| P&L t-stat, gross, unsmoothed | -0.34 | 0.29 |
| Sharpe, gross, best-net half-life | 0.16 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.14 |
| best-net half-life | 40 | 60 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.18 | **0.04** | -0.06 | 0.19 | 0.06 |
| unsmoothed (h0) | -0.10 | -0.23 | -0.03 | 0.46 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | 0.01 | -0.06 | 0.00 | 0.07 | -0.12 | -0.16 | -0.04 | -0.14 | 0.04 | 0.10 | 0.07 | 0.06 | 0.00 | 0.07 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.10 | -10.85% | 9.65% | 76.6% |
| 2 | -1.06 | -0.38 | -7.42% | 4.54% | 36.0% |
| 5 | -0.66 | -0.10 | -3.25% | 2.50% | 19.8% |
| 10 | -0.39 | 0.07 | -1.53% | 1.55% | 12.3% |
| 20 | -0.21 | 0.18 | -0.66% | 0.97% | 7.7% |
| 40 | -0.18 | 0.16 | -0.50% | 0.69% | 5.5% |
| 60 | -0.19 | 0.13 | -0.50% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.09 | -0.07 | -0.02 | 0.02 | 0.06 | 0.04 | 0.01 | -0.04 | 0.03 | 0.06 | 0.02 | 0.05 | 0.05 | 0.05 | 0.07 | 0.03 | -0.04 | -0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.17 | -0.53 | -1.39 | -2.71 | 0.04 | -0.25 |
| 2013 | 0.12 | 0.87 | 0.29 | 1.85 | 0.41 | 0.72 | 0.22 |
| 2014 | -0.06 | -0.04 | -0.70 | -2.73 | -4.40 | 0.80 | 0.20 |
| 2015 | -0.32 | -0.94 | -1.40 | 0.19 | -0.96 | -0.88 | -1.30 |
| 2016 | 0.20 | -0.82 | -1.21 | 0.26 | -0.85 | -0.16 | -0.55 |
| 2017 | -0.21 | 0.87 | 0.47 | -0.13 | -1.68 | 0.47 | 0.14 |
| 2018 | -0.17 | 0.19 | -0.19 | -0.43 | -1.44 | 0.03 | -0.30 |
| 2019 | 0.01 | -1.24 | -1.55 | 1.29 | 0.46 | -1.34 | -1.63 |
| 2020 | 0.01 | 1.00 | 0.68 | 0.19 | -0.41 | 0.63 | 0.34 |
| 2021 | -0.04 | 1.50 | 1.12 | -0.93 | -1.68 | 1.13 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.18

- Top 1% of name-days: 155% of the gross P&L (34% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.33% against 0.56%).
- Against the market: long side 0.48% a year (Sharpe 0.15), short side 0.11% (Sharpe 0.03; positive = its names lagged the market); long share 82%. Raw: long 8.33%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -64% | -0.36% | -0.22 | 0.17 |
| mid | 116% | 0.65% | 0.35 | 0.28 |
| high | 48% | 0.27% | 0.12 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.208% | 37.3% | 966 |
| FSLR@2006-11-17 | FSLR | -0.196% | -35.1% | 2517 |
| BODY@2010-10-15 | BODY | -0.190% | -34.1% | 398 |
| DB@2004-01-02 | DB | 0.143% | 25.6% | 2517 |
| PLUG@2004-01-02 | PLUG | -0.123% | -22.0% | 400 |
| FB@2012-05-18 | FB | 0.122% | 21.9% | 2162 |
| DALw@2007-04-26 | DAL | 0.119% | 21.3% | 2517 |
| TKMR@2010-11-15 | ABUS | -0.118% | -21.2% | 433 |
| SGMS@2004-01-02 | SGMS | -0.115% | -20.5% | 2517 |
| CARA@2014-01-31 | CARA | 0.114% | 20.4% | 574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.03679 | -48.6% | -1.7864% | -32.1% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | 0.06125 | -20.0% | -1.2250% | -22.0% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | -0.02989 | 36.0% | -1.0771% | -19.3% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.04473 | -21.1% | 0.9417% | 16.9% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.02056 | -41.2% | 0.8473% | 15.2% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.01638 | -49.5% | -0.8101% | -14.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00821 | 96.0% | 0.7877% | 14.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00650 | 120.1% | 0.7809% | 14.0% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | -0.05835 | 12.7% | -0.7419% | -13.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00566 | 130.4% | 0.7379% | 13.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: -60% of the gross P&L (17% of the absolute contributions); top 10 names: -95%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -1.84% against -0.99%).
- Against the market: long side 1.88% a year (Sharpe 0.24), short side -2.88% (Sharpe -0.36; positive = its names lagged the market); long share -189%. Raw: long 8.97%, short -9.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | -0.35% | -0.07 | 0.13 |
| mid | -17% | 0.17% | 0.03 | 0.21 |
| high | 82% | -0.82% | -0.12 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYRX@2015-07-24 | CYRX | -0.809% | 81.6% | 19 |
| RARX@2016-10-26 | RARX | 0.668% | -67.3% | 5 |
| AIMT@2015-08-06 | AIMT | 0.604% | -60.9% | 36 |
| TLRY@2018-07-19 | TLRY | 0.493% | -49.7% | 47 |
| GBT@2015-08-12 | GBT | 0.485% | -48.9% | 79 |
| AMC@2013-12-18 | AMC | -0.467% | 47.1% | 72 |
| BLUE@2013-06-19 | BLUE | -0.463% | 46.7% | 95 |
| TTWO@2004-01-02 | TTWO | 0.448% | -45.2% | 173 |
| AMD@2004-01-02 | AMD | -0.436% | 43.9% | 224 |
| SINA@2004-01-02 | SINA | 0.418% | -42.1% | 92 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.06510 | 101.1% | 6.5817% | -66.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.06063 | 95.2% | -5.7738% | 58.3% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.19173 | 27.9% | -5.3577% | 54.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.02975 | 171.6% | 5.1047% | -51.5% |  |
| 2015-06-01 | SINA@2004-01-02 | SINA | 0.19176 | 23.3% | 4.4633% | -45.0% |  |
| 2018-09-25 | TGTX@2013-05-30 | TGTX | 0.08889 | -44.3% | -3.9401% | 39.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.05890 | 62.1% | -3.6578% | 36.9% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.07308 | -49.7% | 3.6307% | -36.6% |  |
| 2020-08-10 | SRNE@2013-10-25 | SRNE | 0.11470 | 30.5% | 3.4999% | -35.3% |  |
| 2018-01-22 | VR@2007-07-25 | VR | 0.07655 | 44.0% | 3.3703% | -34.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | -0.06 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **65,536**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
