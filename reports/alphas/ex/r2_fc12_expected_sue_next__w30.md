# r2_fc12_expected_sue_next__w30

F = 0.35 sue + 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3] (seasonal EPS surprises, each clipped +-3, all public by the latest release), in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 30 (FC12 c).

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.08 / -0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.32 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -100% / 15% / 23% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.21 |
| IC t-stat (Newey-West, 10 lags) | 3.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 2.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.11 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.13 | -0.30 |
| residual Sharpe after momentum and reversal | 0.08 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.14 |
| rank IC x 100 | 0.21 | 0.28 |
| IC t-stat | 3.64 | 4.40 |
| P&L t-stat, gross, unsmoothed | -0.40 | -0.92 |
| Sharpe, gross, best-net half-life | 0.26 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.28 |
| best-net half-life | 20 | 20 |
| style R² | 0.40 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.31 | **0.08** | 0.22 | 0.01 | 0.33 |
| unsmoothed (h0) | -0.13 | -0.28 | 0.23 | 0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.17 | -0.05 | 0.02 | -0.02 | -0.06 | 0.52 | -0.04 | 0.09 | 0.21 | -0.18 | -0.21 | 0.03 | -0.06 | 0.25 | 0.40 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.13 | -3.24% | 2.60% | 20.6% |
| 2 | -0.71 | 0.01 | -1.88% | 1.64% | 13.0% |
| 5 | -0.43 | 0.22 | -0.86% | 1.05% | 8.3% |
| 10 | -0.22 | 0.31 | -0.38% | 0.66% | 5.2% |
| 20 | -0.18 | 0.26 | -0.29% | 0.46% | 3.6% |
| 40 | -0.25 | 0.13 | -0.41% | 0.37% | 3.0% |
| 60 | -0.28 | 0.09 | -0.45% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.23 | 0.25 | 0.25 | 0.24 | 0.24 | 0.22 | 0.21 | 0.19 | 0.20 | 0.19 | 0.20 | 0.21 | 0.21 | 0.21 | 0.20 | 0.22 | 0.23 | 0.22 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 1.53 | 0.99 | -0.25 | -1.32 | 1.67 | 1.22 |
| 2013 | 0.24 | 0.91 | 0.07 | -0.66 | -1.97 | 0.99 | 0.30 |
| 2014 | 0.27 | 0.93 | 0.07 | 0.88 | -0.43 | 0.48 | -0.23 |
| 2015 | 0.50 | 1.09 | 0.54 | 1.00 | 0.01 | 1.03 | 0.57 |
| 2016 | 0.17 | -0.08 | -0.65 | -0.30 | -1.26 | -0.31 | -0.79 |
| 2017 | 0.51 | 0.98 | 0.38 | 0.18 | -0.77 | 0.80 | 0.30 |
| 2018 | -0.07 | -0.16 | -0.86 | -1.16 | -2.13 | -0.43 | -1.02 |
| 2019 | -0.43 | -1.31 | -1.91 | -1.84 | -2.74 | -1.14 | -1.65 |
| 2020 | 0.44 | -0.51 | -0.82 | 0.24 | -0.42 | -0.47 | -0.75 |
| 2021 | 0.33 | 0.78 | 0.30 | 0.54 | -0.25 | 0.84 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.31

- Top 1% of name-days: -100% of the gross P&L (15% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.53% against 0.52%).
- Against the market: long side 0.45% a year (Sharpe 0.34), short side 0.07% (Sharpe 0.06; positive = its names lagged the market); long share 87%. Raw: long 8.32%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.41% | 0.47 | 0.29 |
| mid | 19% | 0.10% | 0.12 | 0.32 |
| high | 3% | 0.01% | 0.01 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.056% | 10.6% | 2517 |
| NIHD@2004-01-02 | NIHD | 0.055% | 10.5% | 420 |
| CTRN@2005-05-18 | CTRN | 0.054% | 10.3% | 2141 |
| ASPS@2009-08-10 | ASPS | -0.052% | -9.9% | 1862 |
| ZUMZ@2005-05-06 | ZUMZ | 0.049% | 9.3% | 2129 |
| ANR@2005-02-15 | ANR | 0.041% | 7.8% | 564 |
| CRM@2004-06-23 | CRM | -0.040% | -7.8% | 2517 |
| ANF@2004-01-02 | ANF | -0.040% | -7.6% | 2386 |
| AEOS@2004-01-02 | AEO | -0.039% | -7.4% | 2384 |
| LE@2014-04-07 | LE | 0.038% | 7.3% | 1436 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00622 | 55.4% | 0.3442% | 6.6% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00309 | 85.2% | 0.2632% | 5.1% |  |
| 2012-05-16 | JCP@2004-01-02 | JCP | -0.01046 | -19.7% | 0.2062% | 4.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00202 | 95.9% | 0.1940% | 3.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00151 | 124.5% | 0.1879% | 3.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00150 | 120.1% | 0.1797% | 3.4% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.00450 | 39.2% | -0.1766% | -3.4% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.00634 | -27.5% | 0.1742% | 3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1633% | -3.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00128 | 121.7% | -0.1563% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 312% of the gross P&L (23% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.26% against -0.40%).
- Against the market: long side -0.27% a year (Sharpe -0.10), short side -0.14% (Sharpe -0.05; positive = its names lagged the market); long share 66%. Raw: long 8.17%, short -8.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -251% | 1.00% | 0.54 | 0.29 |
| mid | 54% | -0.21% | -0.13 | 0.31 |
| high | 297% | -1.18% | -0.62 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANF@2004-01-02 | ANF | -0.227% | 57.2% | 1193 |
| FL@2004-01-02 | FL | -0.161% | 40.5% | 1145 |
| LE@2014-04-07 | LE | 0.153% | -38.7% | 706 |
| DSW@2005-06-29 | DBI | -0.141% | 35.5% | 837 |
| ZUMZ@2005-05-06 | ZUMZ | 0.140% | -35.2% | 1059 |
| CTRN@2005-05-18 | CTRN | 0.138% | -34.7% | 696 |
| BBBY@2004-01-02 | BBBY | -0.135% | 34.0% | 969 |
| THO@2004-01-02 | THO | 0.127% | -32.0% | 1186 |
| AEOS@2004-01-02 | AEO | -0.126% | 31.7% | 1174 |
| MOV@2004-01-02 | MOV | -0.126% | 31.7% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.01598 | 62.1% | -0.9924% | 25.0% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.02864 | -27.5% | 0.7870% | -19.9% |  |
| 2012-11-27 | RAH@2004-01-02 | RAH | 0.02692 | 26.4% | 0.7117% | -18.0% |  |
| 2012-08-30 | CIEN@2004-01-02 | CIEN | 0.03641 | -19.5% | -0.7100% | 17.9% |  |
| 2021-12-03 | DOCU@2018-04-27 | DOCU | 0.01557 | -42.2% | -0.6573% | 16.6% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.02200 | -25.7% | -0.5661% | 14.3% |  |
| 2012-08-08 | DF@2004-01-02 | DF | 0.01335 | 40.6% | 0.5417% | -13.7% |  |
| 2019-09-03 | CONN@2004-01-02 | CONN | 0.02916 | 18.3% | 0.5337% | -13.5% |  |
| 2021-12-03 | SPWH@2014-04-17 | SPWH | -0.02652 | -19.7% | 0.5214% | -13.2% |  |
| 2020-03-03 | OMER@2009-10-08 | OMER | 0.00941 | 55.4% | 0.5209% | -13.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.16 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **61,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
