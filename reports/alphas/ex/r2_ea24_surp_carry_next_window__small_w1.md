# r2_ea24_surp_carry_next_window__small_w1

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(1) (mostly the reaction rows), less liquid half (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 19% / -12% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0067 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.2% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / -0.65% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | 0.30 |
| residual Sharpe after momentum and reversal | 0.51 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.53 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 1.28 | 1.57 |
| P&L t-stat, gross, unsmoothed | -0.23 | 1.01 |
| Sharpe, gross, best-net half-life | 0.51 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.51** | 0.09 | -0.05 | 0.04 |
| unsmoothed (h0) | -0.08 | -0.07 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | -0.06 | 0.04 | -0.01 | -0.03 | 0.16 | 0.07 | 0.09 | 0.05 | -0.11 | -0.13 | 0.01 | -0.13 | 0.06 | 0.07 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | -0.08 | -4.73% | 4.04% | 32.1% |
| 2 | -0.23 | 0.15 | -1.38% | 2.14% | 17.0% |
| 5 | -0.31 | 0.16 | -1.16% | 1.59% | 12.6% |
| 10 | -0.39 | 0.09 | -1.29% | 1.39% | 11.1% |
| 20 | 0.12 | 0.44 | 0.28% | 0.56% | 4.4% |
| 40 | 0.18 | 0.47 | 0.42% | 0.44% | 3.5% |
| 60 | 0.23 | 0.51 | 0.53% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.02 | -0.01 | 0.05 | 0.05 | -0.06 | -0.11 | -0.02 | -0.01 | 0.10 | 0.23 | 0.09 | 0.08 | 0.12 | 0.06 | 0.02 | 0.13 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 1.27 | 0.21 | 0.05 | 0.91 | 0.69 | 0.21 | 0.05 |
| 2014 | -0.19 | 0.71 | 0.36 | -1.70 | -2.25 | 0.71 | 0.36 |
| 2015 | -0.11 | 1.89 | 1.55 | -0.02 | -0.83 | 1.89 | 1.55 |
| 2016 | -0.10 | -1.11 | -1.41 | -0.37 | -0.80 | -1.11 | -1.41 |
| 2017 | 0.47 | 1.40 | 1.11 | 0.38 | -0.19 | 1.40 | 1.11 |
| 2018 | -0.10 | 0.47 | 0.13 | -1.09 | -1.74 | 0.47 | 0.13 |
| 2019 | 0.37 | -0.40 | -0.70 | 0.04 | -0.37 | -0.40 | -0.70 |
| 2020 | 0.37 | 0.53 | 0.25 | 0.64 | -0.01 | 0.53 | 0.25 |
| 2021 | -0.05 | 1.57 | 1.26 | 1.45 | 0.75 | 1.57 | 1.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: 21% of the gross P&L (19% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.04% against 1.14%).
- Against the market: long side 1.80% a year (Sharpe 0.83), short side -0.65% (Sharpe -0.31; positive = its names lagged the market); long share 157%. Raw: long 7.43%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 162% | 1.85% | 0.91 | 0.52 |
| mid | -58% | -0.66% | -0.49 | 0.29 |
| high | -5% | -0.05% | -0.28 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSUR@2004-01-02 | OSUR | 0.151% | 13.3% | 1176 |
| LPSN@2004-01-02 | LPSN | -0.143% | -12.6% | 2054 |
| PTCT@2013-06-20 | PTCT | 0.120% | 10.6% | 1368 |
| TWST@2018-10-31 | TWST | -0.104% | -9.2% | 425 |
| LJPC@2004-01-02 | LJPC | 0.101% | 8.9% | 448 |
| AGS@2018-01-26 | AGS | 0.098% | 8.6% | 232 |
| USNA@2004-01-02 | USNA | -0.091% | -8.0% | 2064 |
| FLDM@2011-02-10 | FLDM | -0.091% | -8.0% | 755 |
| RUBI@2014-04-02 | MGNI | -0.089% | -7.8% | 873 |
| TSRO@2012-06-28 |  | -0.088% | -7.8% | 1251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00390 | 193.5% | 0.7542% | 6.6% |  |
| 2013-10-23 | USNA@2004-01-02 | USNA | 0.05272 | -13.7% | -0.7232% | -6.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00302 | 230.9% | 0.6965% | 6.1% |  |
| 2013-10-25 | AMHC@2004-01-02 | HWAY | -0.02238 | -31.0% | 0.6942% | 6.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00622 | 108.0% | -0.6716% | -5.9% |  |
| 2017-05-04 | OSUR@2004-01-02 | OSUR | 0.03648 | 18.4% | 0.6710% | 5.9% |  |
| 2013-11-05 | AEIS@2004-01-02 | AEIS | 0.02102 | 25.8% | 0.5414% | 4.8% |  |
| 2020-03-18 | ACMR@2017-11-03 | ACMR | 0.01897 | -28.2% | -0.5346% | -4.7% |  |
| 2013-11-08 | HMSY@2004-01-02 | HMSY | -0.02238 | 22.5% | -0.5027% | -4.4% |  |
| 2019-08-08 | AGS@2018-01-26 | AGS | -0.00955 | -52.0% | 0.4960% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: 177% of the gross P&L (20% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -1.53% against -0.61%).
- Against the market: long side 0.22% a year (Sharpe 0.03), short side -0.84% (Sharpe -0.14; positive = its names lagged the market); long share -35%. Raw: long 2.14%, short -2.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | -0.48% | -0.07 | 0.20 |
| mid | 21% | -0.13% | -0.03 | 0.10 |
| high | -0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADMS@2014-04-10 | ADMS | -0.717% | 117.5% | 26 |
| ASPS@2009-08-10 | ASPS | -0.681% | 111.6% | 83 |
| FOSL@2004-01-02 | FOSL | 0.440% | -72.2% | 28 |
| DLTH@2015-11-20 | DLTH | -0.436% | 71.4% | 2 |
| VREX@2017-01-30 | VREX | 0.429% | -70.4% | 25 |
| EXPR@2010-05-13 | EXPR | 0.399% | -65.5% | 7 |
| KRNT@2015-04-02 | KRNT | -0.398% | 65.2% | 30 |
| ADPT@2014-06-25 | ADPT | 0.384% | -62.9% | 22 |
| LE@2014-04-07 | LE | 0.367% | -60.2% | 4 |
| PBYI@2012-10-19 | PBYI | 0.341% | -55.8% | 37 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-05 | ADMS@2014-04-10 | ADMS | 0.20868 | -32.8% | -6.8529% | 112.5% |  |
| 2016-12-01 | EXPR@2010-05-13 | EXPR | -0.18822 | -20.4% | 3.8320% | -62.9% |  |
| 2019-12-05 | DLTH@2015-11-20 | DLTH | -0.15419 | 24.6% | -3.7906% | 62.2% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.11104 | -28.4% | -3.1536% | 51.8% |  |
| 2016-08-18 | BGG@2004-01-02 | BGG | -0.23440 | -13.4% | 3.1396% | -51.6% |  |
| 2020-05-13 | INFN@2007-06-07 | INFN | 0.12187 | -25.3% | -3.0888% | 50.7% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.08662 | 33.8% | -2.9276% | 48.1% |  |
| 2016-03-10 | OME@2004-01-02 | OME | 0.12581 | -22.1% | -2.7836% | 45.7% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.07915 | -35.0% | 2.7715% | -45.5% |  |
| 2019-12-05 | HOME@2016-08-04 | HOME | 0.07323 | -35.9% | -2.6293% | 43.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | -0.10 | nan |

## Trials

Trials in this window, every evaluation counted: **62,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
