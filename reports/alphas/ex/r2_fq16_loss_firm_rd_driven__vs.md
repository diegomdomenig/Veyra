# r2_fq16_loss_firm_rd_driven__vs

The main score sized by inverse volatility.

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.99 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.21 / 1.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 12% / 31% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 1.62 |
| IC t-stat (Newey-West, 10 lags) | 4.78 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 5.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.74 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.79 |
| Sharpe, net, traded one session later | 0.79 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 3.21% |
| daily turnover | 4.2% |
| cost-model cost a year | 2.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.10% / 0.82% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.79 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.94 | 0.73 |
| residual Sharpe after momentum and reversal | 0.99 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.04 |
| rank IC x 100 | 0.71 | 1.03 |
| IC t-stat | 4.78 | 5.77 |
| P&L t-stat, gross, unsmoothed | 2.74 | 2.10 |
| Sharpe, gross, best-net half-life | 0.98 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 | 0.63 |
| best-net half-life | 40 | 60 |
| style R² | 0.07 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.98 | **0.99** | 0.14 | -0.08 | 0.03 |
| unsmoothed (h0) | 0.94 | 0.94 | 0.13 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.10 | -0.05 | 0.01 | 0.02 | -0.09 | 0.13 | 0.07 | 0.09 | 0.09 | -0.11 | -0.14 | 0.04 | -0.08 | 0.10 | 0.07 | 0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.73 | 0.94 | 3.10% | 0.64% | 5.1% |
| 2 | 0.75 | 0.94 | 3.15% | 0.58% | 4.6% |
| 5 | 0.73 | 0.93 | 3.08% | 0.57% | 4.5% |
| 10 | 0.72 | 0.91 | 3.00% | 0.55% | 4.4% |
| 20 | 0.70 | 0.89 | 2.91% | 0.54% | 4.3% |
| 40 | 0.79 | 0.98 | 3.21% | 0.52% | 4.2% |
| 60 | 0.78 | 0.97 | 3.11% | 0.52% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.71 | 0.73 | 0.71 | 0.71 | 0.70 | 0.69 | 0.68 | 0.66 | 0.66 | 0.66 | 0.65 | 0.65 | 0.62 | 0.61 | 0.62 | 0.64 | 0.63 | 0.66 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.70 | 1.54 | 1.51 | 1.32 | 1.70 | 1.54 |
| 2013 | -0.03 | 0.17 | -0.03 | 0.35 | 0.13 | 0.17 | -0.03 |
| 2014 | 1.24 | 0.79 | 0.60 | 0.91 | 0.70 | 0.79 | 0.60 |
| 2015 | 0.26 | 1.11 | 0.91 | 1.47 | 1.25 | 1.11 | 0.91 |
| 2016 | 0.02 | -1.21 | -1.43 | -0.70 | -0.93 | -1.21 | -1.43 |
| 2017 | -0.07 | -1.14 | -1.34 | -1.16 | -1.39 | -1.14 | -1.34 |
| 2018 | 2.00 | 2.75 | 2.55 | 2.47 | 2.25 | 2.75 | 2.55 |
| 2019 | 0.52 | 0.16 | -0.04 | 0.07 | -0.14 | 0.16 | -0.04 |
| 2020 | 0.90 | 2.05 | 1.86 | 1.49 | 1.28 | 2.05 | 1.86 |
| 2021 | 1.91 | 2.54 | 2.36 | 2.37 | 2.18 | 2.54 | 2.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.98

- Top 1% of name-days: 32% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 4.47% against 3.99%).
- Against the market: long side 3.10% a year (Sharpe 0.53), short side 0.82% (Sharpe 0.14; positive = its names lagged the market); long share 79%. Raw: long 10.95%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 1.31% | 0.48 | 0.41 |
| mid | 26% | 1.03% | 0.39 | 0.35 |
| high | 41% | 1.65% | 0.82 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.449% | 11.3% | 223 |
| SGEN@2004-01-02 | SGEN | 0.285% | 7.1% | 2476 |
| CRM@2004-06-23 | CRM | 0.246% | 6.2% | 1203 |
| ISIS@2004-01-02 | IONS | 0.242% | 6.1% | 2037 |
| HTI@2004-11-01 | HALO | 0.223% | 5.6% | 2001 |
| PCRX@2011-02-03 | PCRX | -0.221% | -5.6% | 1329 |
| BSX@2004-01-02 | BSX | -0.207% | -5.2% | 1032 |
| VRTX@2004-01-02 | VRTX | 0.202% | 5.1% | 1349 |
| MDV@2006-03-15 |  | 0.195% | 4.9% | 730 |
| HGSI@2004-01-02 |  | -0.182% | -4.6% | 130 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01969 | 97.6% | -1.9226% | -4.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02754 | 54.5% | -1.4995% | -3.8% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.14212 | 8.6% | -1.2288% | -3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00937 | 130.4% | 1.2219% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00526 | 230.9% | 1.2149% | 3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00686 | 168.1% | -1.1534% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00619 | 171.6% | -1.0622% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00587 | 170.8% | -1.0021% | -2.5% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.02536 | 38.4% | -0.9746% | -2.4% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01658 | 55.4% | 0.9176% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.94

- Top 1% of name-days: 20% of the gross P&L (12% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 1.15 (return a year 4.43% against 3.99%).
- Against the market: long side 3.35% a year (Sharpe 0.55), short side 0.56% (Sharpe 0.09; positive = its names lagged the market); long share 86%. Raw: long 11.21%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.60% | 0.55 | 0.42 |
| mid | 24% | 0.95% | 0.34 | 0.35 |
| high | 36% | 1.44% | 0.67 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.419% | 10.5% | 137 |
| SGEN@2004-01-02 | SGEN | 0.305% | 7.6% | 2412 |
| VRTX@2004-01-02 | VRTX | 0.255% | 6.4% | 1109 |
| CRM@2004-06-23 | CRM | 0.255% | 6.4% | 1043 |
| HTI@2004-11-01 | HALO | 0.231% | 5.8% | 1748 |
| HGSI@2004-01-02 |  | -0.214% | -5.4% | 130 |
| BMRN@2004-01-02 | BMRN | 0.208% | 5.2% | 2349 |
| BSX@2004-01-02 | BSX | -0.196% | -4.9% | 792 |
| PCRX@2011-02-03 | PCRX | -0.188% | -4.7% | 1152 |
| DYAX@2004-01-02 |  | 0.177% | 4.4% | 544 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02384 | 97.6% | -2.3277% | -5.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.02986 | 54.5% | -1.6259% | -4.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01093 | 130.4% | 1.4261% | 3.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00541 | 230.9% | 1.2484% | 3.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00670 | 168.1% | -1.1264% | -2.8% |  |
| 2012-02-08 | IMA@2004-01-02 | ALR | -0.12332 | 8.6% | -1.0662% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00597 | 170.8% | -1.0197% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00558 | 171.6% | -0.9568% | -2.4% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.01722 | 55.4% | 0.9533% | 2.4% |  |
| 2012-02-15 | ALNY@2004-05-28 | ALNY | 0.06467 | 14.3% | 0.9247% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 0.42 | 1.15 |

## Trials

Trials in this window, every evaluation counted: **29,220**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
