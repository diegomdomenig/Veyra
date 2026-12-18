# r2_fc12_expected_sue_next__lag4_w2

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 2.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.96 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.97 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 27% / -12% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0045 / 1.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -2.19 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 16.7% |
| cost-model cost a year | 8.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / 1.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 1.02 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.74 | 0.67 |
| residual Sharpe after momentum and reversal | 0.96 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 1.02 |
| rank IC x 100 | 0.17 | 0.12 |
| IC t-stat | 2.24 | 1.45 |
| P&L t-stat, gross, unsmoothed | 2.38 | 2.13 |
| Sharpe, gross, best-net half-life | 0.95 | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.25 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.96** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.74 | 0.74 | 0.03 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.01 | 0.02 | -0.01 | -0.01 | -0.02 | 0.02 | 0.03 | -0.04 | 0.06 | 0.02 | 0.03 | -0.03 | 0.02 | -0.03 | 0.01 | 0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.74 | -1.17% | 3.89% | 30.9% |
| 2 | 0.12 | 0.95 | 0.33% | 2.11% | 16.7% |
| 5 | -0.06 | 0.74 | -0.14% | 1.64% | 13.0% |
| 10 | -0.24 | 0.54 | -0.52% | 1.52% | 12.1% |
| 20 | -0.32 | 0.36 | -0.65% | 1.12% | 8.9% |
| 40 | -0.89 | -0.48 | -1.46% | 0.42% | 3.3% |
| 60 | -0.86 | -0.48 | -1.44% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.03 | 0.03 | 0.02 | -0.00 | 0.04 | -0.10 | -0.07 | 0.02 | -0.09 | -0.09 | 0.03 | 0.09 | 0.07 | 0.02 | 0.04 | -0.06 | -0.10 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.69 | 1.14 | 1.45 | 0.71 | 1.69 | 1.14 |
| 2013 | -0.28 | 0.99 | 0.11 | -0.41 | -1.39 | 0.99 | 0.11 |
| 2014 | -0.10 | 0.16 | -0.74 | -0.25 | -1.53 | 0.16 | -0.74 |
| 2015 | 0.21 | 1.18 | 0.24 | 1.87 | 0.78 | 1.18 | 0.24 |
| 2016 | 0.14 | 2.36 | 1.51 | 0.56 | -0.56 | 2.36 | 1.51 |
| 2017 | 0.76 | 2.16 | 1.21 | 2.12 | 0.93 | 2.16 | 1.21 |
| 2018 | -0.31 | 0.59 | -0.23 | -0.53 | -1.64 | 0.59 | -0.23 |
| 2019 | 0.36 | 1.67 | 0.73 | 1.36 | 0.20 | 1.67 | 0.73 |
| 2020 | 0.15 | -0.48 | -1.14 | 0.64 | -0.32 | -0.48 | -1.14 |
| 2021 | 0.49 | 0.00 | -0.95 | 1.02 | 0.12 | 0.00 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: 79% of the gross P&L (27% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 2.55% against 2.54%).
- Against the market: long side 1.33% a year (Sharpe 0.52), short side 1.20% (Sharpe 0.53; positive = its names lagged the market); long share 52%. Raw: long 4.91%, short -2.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 1.43% | 0.83 | 0.12 |
| mid | 22% | 0.56% | 0.34 | 0.13 |
| high | 22% | 0.56% | 0.32 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.159% | -6.2% | 486 |
| AVII@2004-01-02 | SRPT | -0.152% | -6.0% | 340 |
| BONT@2004-01-02 | BONT | -0.146% | -5.7% | 16 |
| HIBB@2004-01-02 | HIBB | 0.143% | 5.6% | 47 |
| UVV@2004-01-02 | UVV | 0.140% | 5.5% | 353 |
| SCVL@2004-01-02 | SCVL | -0.130% | -5.1% | 12 |
| RRC@2004-01-02 | RRC | -0.124% | -4.9% | 448 |
| CTRN@2005-05-18 | CTRN | 0.120% | 4.7% | 24 |
| FL@2004-01-02 | FL | 0.117% | 4.6% | 101 |
| DY@2004-01-02 | DY | -0.108% | -4.3% | 80 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-26 | CRM@2004-06-23 | CRM | 0.04893 | 26.0% | 1.2744% | 5.0% |  |
| 2018-05-24 | UVV@2004-01-02 | UVV | 0.03680 | 29.7% | 1.0937% | 4.3% |  |
| 2020-08-28 | NTNX@2016-09-30 | NTNX | 0.03605 | 29.2% | 1.0517% | 4.1% |  |
| 2014-01-16 | AVII@2004-01-02 | SRPT | -0.02359 | 40.1% | -0.9470% | -3.7% |  |
| 2020-05-27 | BOOT@2014-10-30 | BOOT | -0.05647 | 15.3% | -0.8629% | -3.4% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.01346 | -64.0% | -0.8616% | -3.4% |  |
| 2018-11-21 | FL@2004-01-02 | FL | 0.05748 | 14.9% | 0.8567% | 3.4% |  |
| 2013-08-21 | SPLS@2004-01-02 | SPLS | 0.05453 | -15.3% | -0.8338% | -3.3% |  |
| 2018-11-20 | JEC@2004-01-02 | JEC | -0.06208 | -10.8% | 0.6708% | 2.6% |  |
| 2020-05-26 | VSAT@2004-01-02 | VSAT | -0.04819 | 13.2% | -0.6379% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 10% of the gross P&L (18% of the absolute contributions); top 10 names: -37%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.88% against 2.81%).
- Against the market: long side 0.88% a year (Sharpe 0.26), short side 1.91% (Sharpe 0.58; positive = its names lagged the market); long share 32%. Raw: long 4.28%, short -1.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 2.25% | 0.82 | 0.10 |
| mid | 7% | 0.19% | 0.08 | 0.11 |
| high | 13% | 0.38% | 0.17 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.392% | -13.9% | 98 |
| ASPS@2009-08-10 | ASPS | -0.291% | -10.4% | 123 |
| NMBL@2013-12-13 | NMBL | 0.195% | 6.9% | 2 |
| FOSL@2004-01-02 | FOSL | -0.184% | -6.5% | 89 |
| GEB@2004-01-02 | INO | -0.182% | -6.5% | 36 |
| NVAX@2004-01-02 | NVAX | -0.159% | -5.6% | 36 |
| PRAA@2004-01-02 | PRAA | -0.145% | -5.1% | 128 |
| DKS@2004-01-02 | DKS | -0.143% | -5.1% | 15 |
| AEGR@2010-10-22 | AEGR | 0.136% | 4.8% | 39 |
| UVV@2004-01-02 | UVV | 0.133% | 4.7% | 76 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.04320 | -64.0% | -2.7651% | -9.8% |  |
| 2017-03-07 | NMBL@2013-12-13 | NMBL | 0.04264 | 46.3% | 1.9733% | 7.0% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.04250 | 40.0% | -1.6996% | -6.1% |  |
| 2015-08-11 | ENV@2010-07-29 | ENV | -0.04271 | -35.0% | 1.4955% | 5.3% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.04557 | -28.4% | -1.2941% | -4.6% |  |
| 2020-08-26 | CRM@2004-06-23 | CRM | 0.04893 | 26.0% | 1.2744% | 4.5% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.02296 | -54.9% | 1.2597% | 4.5% |  |
| 2016-05-11 | FOSL@2004-01-02 | FOSL | 0.04219 | -29.1% | -1.2267% | -4.4% |  |
| 2018-05-24 | UVV@2004-01-02 | UVV | 0.03680 | 29.7% | 1.0937% | 3.9% |  |
| 2015-05-12 | DEPO@2004-01-02 | DEPO | -0.06588 | -16.3% | 1.0742% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | -0.00 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **62,190**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
