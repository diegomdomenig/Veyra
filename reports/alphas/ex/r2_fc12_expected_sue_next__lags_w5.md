# r2_fc12_expected_sue_next__lags_w5

The lag terms only, 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3], on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 5.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.63 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.72 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 32% / 12% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 3.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.93 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 18.1% |
| cost-model cost a year | 9.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 1.97% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.44 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.21 | -0.19 |
| residual Sharpe after momentum and reversal | 0.63 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.47 |
| rank IC x 100 | 0.20 | 0.16 |
| IC t-stat | 3.30 | 2.55 |
| P&L t-stat, gross, unsmoothed | 0.72 | -0.66 |
| Sharpe, gross, best-net half-life | 0.70 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.70 | **0.63** | 0.11 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.21 | 0.16 | 0.05 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | -0.02 | 0.01 | -0.03 | -0.04 | 0.12 | -0.02 | -0.02 | 0.11 | -0.05 | -0.05 | -0.00 | 0.00 | 0.03 | 0.04 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.21 | -3.19% | 4.07% | 32.3% |
| 2 | -0.01 | 0.70 | -0.02% | 2.28% | 18.1% |
| 5 | -0.43 | 0.47 | -0.87% | 1.65% | 13.1% |
| 10 | -0.46 | 0.44 | -0.85% | 1.45% | 11.5% |
| 20 | -0.72 | -0.13 | -1.10% | 0.66% | 5.2% |
| 40 | -0.73 | -0.23 | -1.09% | 0.49% | 3.9% |
| 60 | -0.64 | -0.19 | -1.00% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.22 | 0.16 | 0.18 | 0.12 | 0.07 | 0.02 | 0.06 | -0.01 | 0.04 | 0.01 | 0.05 | 0.03 | 0.01 | 0.01 | 0.09 | 0.06 | 0.04 | 0.04 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.90 | 1.07 | 1.19 | 0.20 | 1.90 | 1.07 |
| 2013 | 0.14 | -0.25 | -0.97 | -0.56 | -1.54 | -0.25 | -0.97 |
| 2014 | 0.19 | 0.76 | -0.16 | -1.09 | -2.05 | 0.76 | -0.16 |
| 2015 | 0.11 | 1.00 | 0.21 | -0.20 | -1.14 | 1.00 | 0.21 |
| 2016 | 0.35 | 1.59 | 1.01 | 1.57 | 0.71 | 1.59 | 1.01 |
| 2017 | 0.52 | 1.93 | 1.06 | 0.74 | -0.16 | 1.93 | 1.06 |
| 2018 | 0.13 | 1.28 | 0.46 | 0.32 | -0.68 | 1.28 | 0.46 |
| 2019 | 0.12 | 1.13 | 0.52 | -0.31 | -1.08 | 1.13 | 0.52 |
| 2020 | -0.00 | -1.45 | -2.12 | 0.41 | -0.47 | -1.45 | -2.12 |
| 2021 | 0.28 | 0.11 | -0.51 | 0.23 | -0.51 | 0.11 | -0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.70

- Top 1% of name-days: 59% of the gross P&L (32% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 2.45% against 2.41%).
- Against the market: long side 0.44% a year (Sharpe 0.14), short side 1.97% (Sharpe 0.61; positive = its names lagged the market); long share 18%. Raw: long 6.76%, short -4.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.45% | 0.72 | 0.18 |
| mid | 28% | 0.68% | 0.33 | 0.19 |
| high | 11% | 0.27% | 0.12 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FL@2004-01-02 | FL | -0.214% | -8.9% | 458 |
| SPLK@2012-04-19 | SPLK | 0.211% | 8.8% | 347 |
| GPS@2004-01-02 | GPS | -0.167% | -6.9% | 470 |
| GME@2004-01-02 | GME | 0.160% | 6.7% | 224 |
| SIG@2004-11-16 | SIG | 0.158% | 6.6% | 255 |
| ARO@2004-01-02 | ARO | 0.145% | 6.0% | 46 |
| ESTC@2018-10-05 | ESTC | 0.138% | 5.7% | 43 |
| ANF@2004-01-02 | ANF | -0.130% | -5.4% | 352 |
| FBST@2004-01-02 | EFOI | -0.130% | -5.4% | 36 |
| DCI@2004-01-02 | DCI | 0.127% | 5.3% | 363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-04 | EXPR@2010-05-13 | EXPR | 0.05946 | -23.0% | -1.3665% | -5.7% |  |
| 2019-06-05 | GME@2004-01-02 | GME | -0.03412 | -35.5% | 1.2131% | 5.0% |  |
| 2019-08-23 | FL@2004-01-02 | FL | 0.05760 | -18.9% | -1.0894% | -4.5% |  |
| 2020-12-03 | SPLK@2012-04-19 | SPLK | -0.04202 | -23.3% | 0.9771% | 4.1% |  |
| 2019-08-27 | SXI@2004-01-02 | SXI | 0.04157 | 22.8% | 0.9487% | 3.9% |  |
| 2013-12-06 | ULTA@2007-10-25 | ULTA | 0.04584 | -20.5% | -0.9417% | -3.9% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.02300 | -40.9% | -0.9407% | -3.9% |  |
| 2016-12-01 | GES@2004-01-02 | GES | -0.09092 | -10.2% | 0.9258% | 3.9% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.02022 | 43.1% | -0.8710% | -3.6% |  |
| 2016-12-07 | POWL@2004-01-02 | POWL | 0.05516 | -14.5% | -0.7976% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -157% of the gross P&L (25% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 1.25% against 1.00%).
- Against the market: long side -0.19% a year (Sharpe -0.05), short side 1.20% (Sharpe 0.29; positive = its names lagged the market); long share -19%. Raw: long 5.05%, short -4.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.31% | -0.09 | 0.15 |
| mid | 48% | 0.48% | 0.19 | 0.15 |
| high | 83% | 0.83% | 0.28 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FL@2004-01-02 | FL | -0.334% | -33.3% | 186 |
| GES@2004-01-02 | GES | 0.271% | 27.0% | 86 |
| STGS@2004-01-02 | SSI | -0.252% | -25.2% | 62 |
| SPLK@2012-04-19 | SPLK | 0.249% | 24.8% | 141 |
| SFIX@2017-11-17 | SFIX | 0.247% | 24.6% | 18 |
| MRVL@2004-01-02 | MRVL | 0.245% | 24.4% | 165 |
| ANF@2004-01-02 | ANF | -0.219% | -21.9% | 165 |
| PBYI@2012-10-19 | PBYI | -0.215% | -21.5% | 167 |
| NVAX@2004-01-02 | NVAX | -0.207% | -20.7% | 77 |
| DXPE@2004-01-02 | DXPE | 0.201% | 20.1% | 171 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-13 | VREX@2017-01-30 | VREX | 0.05833 | -32.6% | -1.9021% | -19.0% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.02393 | -72.3% | -1.7300% | -17.3% |  |
| 2017-08-18 | FL@2004-01-02 | FL | 0.05950 | -27.9% | -1.6616% | -16.6% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.02530 | -64.0% | -1.6192% | -16.2% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.02621 | 58.3% | 1.5272% | 15.3% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | -0.04420 | 34.4% | -1.5224% | -15.2% |  |
| 2016-03-10 | FBST@2004-01-02 | EFOI | 0.03615 | -40.9% | -1.4789% | -14.8% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.03089 | 47.2% | -1.4584% | -14.6% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.02312 | 62.5% | -1.4457% | -14.4% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | -0.03056 | 45.1% | -1.3793% | -13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.12 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **62,274**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
