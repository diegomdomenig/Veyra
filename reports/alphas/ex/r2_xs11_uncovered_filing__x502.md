# r2_xs11_uncovered_filing__x502

As main without filings whose only hard item is 5.02 (officer changes).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.62 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.59 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 96% / 46% / 18% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.26 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.94 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 10.3% |
| cost-model cost a year | 4.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 1.35% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.48 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.32 | 0.20 |
| residual Sharpe after momentum and reversal | 0.62 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.55 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.26 | 0.48 |
| P&L t-stat, gross, unsmoothed | 0.94 | 0.59 |
| Sharpe, gross, best-net half-life | 0.45 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.02 |
| best-net half-life | 10 | 10 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.50 | **0.62** | 0.03 | -0.15 | 0.03 |
| unsmoothed (h0) | 0.32 | 0.41 | -0.01 | -0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.10 | 0.00 | 0.08 | -0.05 | -0.10 | 0.06 | 0.16 | 0.02 | 0.09 | -0.03 | -0.04 | -0.06 | -0.05 | -0.02 | 0.06 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.32 | -3.15% | 4.59% | 36.4% |
| 2 | -0.16 | 0.50 | -0.73% | 2.73% | 21.7% |
| 5 | -0.07 | 0.50 | -0.26% | 1.88% | 14.9% |
| 10 | -0.06 | 0.45 | -0.19% | 1.30% | 10.3% |
| 20 | -0.12 | 0.33 | -0.29% | 0.87% | 6.9% |
| 40 | -0.20 | 0.21 | -0.41% | 0.61% | 4.8% |
| 60 | -0.23 | 0.17 | -0.44% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.02 | 0.04 | 0.03 | 0.04 | 0.08 | 0.07 | 0.10 | 0.10 | 0.08 | 0.09 | 0.06 | 0.08 | 0.07 | 0.06 | 0.04 | 0.05 | 0.07 | 0.07 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.83 | 1.13 | 1.48 | 0.36 | 1.60 | 0.97 |
| 2013 | -0.10 | 1.10 | 0.31 | -1.31 | -2.52 | 1.63 | 0.93 |
| 2014 | -0.14 | -0.36 | -1.07 | 0.05 | -1.04 | -0.23 | -0.89 |
| 2015 | 0.13 | 1.60 | 1.03 | 1.51 | 0.47 | 1.65 | 1.15 |
| 2016 | 0.12 | 1.88 | 1.23 | 2.50 | 1.47 | 1.60 | 1.02 |
| 2017 | 0.05 | -1.11 | -1.70 | -1.60 | -2.31 | -0.88 | -1.43 |
| 2018 | -0.00 | 0.12 | -0.40 | 0.29 | -0.57 | 0.24 | -0.27 |
| 2019 | 0.22 | 1.51 | 0.86 | 0.74 | -0.30 | 1.07 | 0.49 |
| 2020 | 0.04 | 1.16 | 0.77 | 1.93 | 1.25 | 0.77 | 0.45 |
| 2021 | -0.25 | -2.27 | -2.82 | -2.07 | -2.88 | -2.38 | -2.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.50

- Top 1% of name-days: 96% of the gross P&L (46% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 2.08% against 1.87%).
- Against the market: long side 0.19% a year (Sharpe 0.07), short side 1.65% (Sharpe 0.56; positive = its names lagged the market); long share 10%. Raw: long 8.00%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.98% | 0.37 | 0.32 |
| mid | 70% | 1.32% | 0.53 | 0.36 |
| high | -22% | -0.42% | -0.24 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | 0.229% | 12.2% | 1592 |
| FOSL@2004-01-02 | FOSL | -0.207% | -11.1% | 1705 |
| NVAX@2004-01-02 | NVAX | 0.166% | 8.9% | 527 |
| PACB@2010-10-27 | PACB | -0.154% | -8.2% | 305 |
| AT@2010-07-23 | AT | 0.149% | 8.0% | 311 |
| HAL@2004-01-02 | HAL | 0.133% | 7.1% | 2210 |
| RUN@2015-08-05 | RUN | 0.130% | 6.9% | 1052 |
| ANAC@2010-11-24 |  | 0.127% | 6.8% | 568 |
| RVNC@2014-02-06 | RVNC | -0.126% | -6.7% | 914 |
| SM@2004-01-02 | SM | -0.118% | -6.3% | 2205 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.02768 | 87.7% | -2.4284% | -13.0% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.02647 | 55.7% | 1.4736% | 7.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00730 | 172.2% | -1.2571% | -6.7% |  |
| 2015-10-02 | FOLD@2007-05-31 | FOLD | 0.02053 | -53.5% | -1.0987% | -5.9% |  |
| 2015-11-06 | LXU@2004-01-02 | LXU | -0.02267 | -44.0% | 0.9980% | 5.3% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.02583 | -35.2% | -0.9085% | -4.9% |  |
| 2013-02-20 | HNR@2004-01-02 | HNR | -0.02049 | -40.5% | 0.8299% | 4.4% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.01593 | 47.6% | -0.7585% | -4.1% |  |
| 2020-03-09 | CRC@2014-12-01 | CRC | 0.02667 | -28.4% | -0.7585% | -4.1% |  |
| 2017-11-21 | CYTK@2004-04-29 | CYTK | -0.02946 | -25.7% | 0.7564% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 76% of the gross P&L (15% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 2.19% against 1.69%).
- Against the market: long side -0.30% a year (Sharpe -0.08), short side 1.85% (Sharpe 0.45; positive = its names lagged the market); long share -19%. Raw: long 7.55%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.28% | 0.07 | 0.32 |
| mid | 66% | 1.12% | 0.33 | 0.36 |
| high | 17% | 0.29% | 0.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.361% | -21.4% | 140 |
| LXU@2004-01-02 | LXU | 0.280% | 16.6% | 402 |
| FOSL@2004-01-02 | FOSL | -0.270% | -16.0% | 75 |
| LACO@2004-01-02 | GDEN | 0.214% | 12.7% | 9 |
| RNT@2004-01-02 | PRG | 0.211% | 12.5% | 236 |
| VVI@2004-01-02 | VVI | -0.211% | -12.5% | 165 |
| AAVL@2014-07-31 | ADVM | -0.200% | -11.8% | 44 |
| CDIS@2004-01-02 | HLX | 0.197% | 11.6% | 296 |
| CLN@2004-01-02 | CLSN | -0.196% | -11.6% | 3 |
| TROX@2012-06-18 | TROX | 0.186% | 11.0% | 156 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.02749 | 172.2% | -4.7347% | -28.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.02709 | 87.7% | -2.3762% | -14.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.02256 | -81.2% | -1.8311% | -10.9% | yes |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.03181 | 55.7% | 1.7714% | 10.5% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.02585 | -62.3% | -1.6108% | -9.6% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | 0.02976 | 51.8% | 1.5402% | 9.1% |  |
| 2020-03-13 | WPXw@2011-12-12 | WPX | -0.03477 | 36.0% | -1.2500% | -7.4% |  |
| 2021-01-26 | CTL@2004-01-02 | LUMN | 0.04086 | 28.1% | 1.1479% | 6.8% |  |
| 2012-07-19 | SCSS@2004-01-02 | SCSS | 0.03943 | 26.8% | 1.0558% | 6.3% |  |
| 2014-06-02 | PBYI@2012-10-19 | PBYI | 0.04001 | -25.3% | -1.0140% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.08 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **16,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
