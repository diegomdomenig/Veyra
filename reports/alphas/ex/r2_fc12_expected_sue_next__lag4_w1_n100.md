# r2_fc12_expected_sue_next__lag4_w1_n100

The lag-four term alone, -sue[3] (clipped +-3), on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names (count rule 100 names), w = 1.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.19 / 1.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.14 / 1.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 14% / 2% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0091 / 3.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.65 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -1.75 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 12.8% |
| cost-model cost a year | 6.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.81% / 0.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 1.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.18 | 1.23 |
| residual Sharpe after momentum and reversal | 1.19 | 1.23 |
| Sharpe, gross, returns clipped at ±30% | 1.14 | 1.19 |
| rank IC x 100 | 0.19 | 0.13 |
| IC t-stat | 1.81 | 1.18 |
| P&L t-stat, gross, unsmoothed | 3.65 | 3.84 |
| Sharpe, gross, best-net half-life | 1.05 | 1.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.42 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.18 | **1.19** | 0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 1.18 | 1.19 | 0.01 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.02 | -0.01 | -0.02 | -0.04 | 0.01 | 0.03 | -0.03 | 0.05 | 0.00 | -0.01 | -0.02 | 0.01 | -0.04 | 0.01 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 1.18 | 0.58% | 3.14% | 24.9% |
| 2 | 0.33 | 1.05 | 0.78% | 1.62% | 12.8% |
| 5 | 0.22 | 0.91 | 0.45% | 1.33% | 10.5% |
| 10 | 0.06 | 0.72 | 0.13% | 1.26% | 10.0% |
| 20 | -0.17 | 0.45 | -0.37% | 1.12% | 8.9% |
| 40 | -0.75 | -0.39 | -1.29% | 0.38% | 3.0% |
| 60 | -0.71 | -0.36 | -1.24% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.12 | 0.09 | 0.09 | 0.12 | 0.04 | 0.06 | -0.10 | -0.06 | -0.16 | -0.10 | -0.04 | -0.03 | 0.10 | 0.10 | -0.03 | -0.07 | -0.10 | -0.10 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.80 | 0.28 | 0.80 | 0.28 | 0.77 | 0.44 |
| 2013 | 0.30 | 1.87 | 0.81 | 1.87 | 0.81 | 2.14 | 1.47 |
| 2014 | 0.25 | 0.69 | -0.49 | 0.69 | -0.49 | 0.95 | 0.10 |
| 2015 | 0.10 | 2.17 | 1.15 | 2.17 | 1.15 | 1.57 | 0.75 |
| 2016 | -0.16 | 0.08 | -0.84 | 0.08 | -0.84 | 1.86 | 1.18 |
| 2017 | 0.91 | 2.52 | 1.43 | 2.52 | 1.43 | 2.41 | 1.59 |
| 2018 | -0.54 | -0.42 | -1.49 | -0.42 | -1.49 | -0.70 | -1.42 |
| 2019 | 0.25 | 1.42 | 0.40 | 1.42 | 0.40 | 1.03 | 0.33 |
| 2020 | -0.10 | 0.44 | -0.53 | 0.44 | -0.53 | -0.55 | -1.29 |
| 2021 | 0.57 | 2.31 | 1.37 | 2.31 | 1.37 | 1.10 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.18

- Top 1% of name-days: 46% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.14 (return a year 3.56% against 3.78%).
- Against the market: long side 2.94% a year (Sharpe 1.13), short side 0.83% (Sharpe 0.35; positive = its names lagged the market); long share 78%. Raw: long 4.90%, short -1.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.42% | 0.62 | 0.07 |
| mid | 29% | 1.10% | 0.59 | 0.07 |
| high | 33% | 1.26% | 0.76 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NPTN@2011-02-02 | NPTN | 0.155% | 4.1% | 36 |
| MANH@2004-01-02 | MANH | 0.149% | 3.9% | 60 |
| INFN@2007-06-07 | INFN | -0.127% | -3.4% | 78 |
| MDCA@2004-01-02 | MDCA | -0.111% | -2.9% | 39 |
| IRBT@2005-11-09 | IRBT | 0.110% | 2.9% | 76 |
| ASTE@2004-01-02 | ASTE | -0.109% | -2.9% | 88 |
| PRAA@2004-01-02 | PRAA | -0.109% | -2.9% | 81 |
| GLUU@2007-03-22 | GLUU | -0.107% | -2.8% | 39 |
| REPH@2014-03-07 | REPH | 0.107% | 2.8% | 2 |
| MED@2004-01-02 | MED | 0.101% | 2.7% | 49 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.01466 | 87.7% | 1.2856% | 3.4% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02694 | -39.7% | 1.0687% | 2.8% |  |
| 2021-11-08 | TTD@2016-09-21 | TTD | -0.02726 | 29.5% | -0.8034% | -2.1% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | -0.02275 | -34.0% | 0.7730% | 2.0% |  |
| 2018-05-10 | MDCA@2004-01-02 | MDCA | 0.02621 | -29.2% | -0.7653% | -2.0% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.01302 | -55.8% | 0.7258% | 1.9% |  |
| 2021-11-09 | NEWR@2014-12-12 | NEWR | 0.01826 | 38.5% | 0.7033% | 1.9% |  |
| 2016-11-09 | SCMP@2007-08-02 | SCMP | -0.02073 | 33.0% | -0.6849% | -1.8% |  |
| 2014-02-26 | DGI@2009-05-14 | DGI | -0.02394 | -27.3% | 0.6528% | 1.7% |  |
| 2018-10-23 | ASTE@2004-01-02 | ASTE | 0.02537 | -24.9% | -0.6311% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.10 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **63,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
