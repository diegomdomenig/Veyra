# r2_in32_plan_stop__vsrun_noiii_h30

IN32: a 10b5-1 plan seller stops although the price is still good. Plan runner at month m: an officer or director (person) with 10b5-1 flagged sales (code S) in at least NEED of the SPAN months before m, as known at D = the 8th session of month m + 1; event at D if (i) no sale by the owner with a trade date in m is known by D, (ii) the owner is on the roster and holds at least 25% of the common stake held 6 months earlier, (iii) the close of D - 1 (log total return) is at or above the lowest close on the plan's sale dates of the 6 months before m; x = +1 per owner, 2 for CEO, CFO, COO, president or chair; score DEC(x, 30); 4 of 5 months; without condition (iii); traded only in firms with a plan runner on the roster passing (ii) checked in the last 30 sessions (stops against runners who kept selling).

Family IN, catalogue idea IN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.20 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.12 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 400% / 19% / 204% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.71 |
| IC t-stat (Newey-West, 10 lags) | -2.20 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.38% / -1.64% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.30 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.30 |
| residual Sharpe after momentum and reversal | 0.20 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.25 |
| rank IC x 100 | -0.14 | -0.14 |
| IC t-stat | -2.20 | -2.15 |
| P&L t-stat, gross, unsmoothed | 0.58 | 1.03 |
| Sharpe, gross, best-net half-life | 0.20 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.02 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.20 | **0.20** | -0.08 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.17 | 0.18 | -0.08 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.03 | -0.04 | 0.04 | 0.04 | -0.11 | -0.05 | -0.06 | -0.04 | 0.04 | 0.02 | 0.05 | 0.02 | -0.01 | 0.02 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.17 | -0.60% | 0.96% | 7.7% |
| 2 | -0.14 | 0.17 | -0.52% | 0.88% | 7.0% |
| 5 | -0.10 | 0.20 | -0.34% | 0.80% | 6.3% |
| 10 | -0.12 | 0.16 | -0.40% | 0.69% | 5.5% |
| 20 | -0.24 | 0.02 | -0.76% | 0.58% | 4.6% |
| 40 | -0.33 | -0.10 | -1.04% | 0.49% | 3.9% |
| 60 | -0.34 | -0.12 | -1.08% | 0.45% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.16 | -0.17 | -0.19 | -0.19 | -0.20 | -0.21 | -0.21 | -0.18 | -0.19 | -0.20 | -0.20 | -0.21 | -0.21 | -0.20 | -0.17 | -0.15 | -0.14 | -0.17 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -0.57 | -0.88 | -0.98 | -1.31 | -0.57 | -0.88 |
| 2013 | -0.18 | 0.01 | -0.32 | -0.13 | -0.48 | 0.01 | -0.32 |
| 2014 | 0.12 | 1.46 | 1.20 | 1.45 | 1.16 | 1.46 | 1.20 |
| 2015 | -0.19 | 0.12 | -0.21 | -0.00 | -0.37 | 0.12 | -0.21 |
| 2016 | 0.26 | 0.61 | 0.33 | 0.45 | 0.12 | 0.61 | 0.33 |
| 2017 | -0.16 | 0.24 | -0.09 | 0.08 | -0.29 | 0.24 | -0.09 |
| 2018 | -0.42 | -0.48 | -0.81 | -0.60 | -0.97 | -0.48 | -0.81 |
| 2019 | -0.18 | 2.08 | 1.78 | 1.93 | 1.60 | 2.08 | 1.78 |
| 2020 | -0.28 | -0.02 | -0.30 | 0.41 | 0.11 | -0.02 | -0.30 |
| 2021 | -0.12 | -1.59 | -1.87 | -1.26 | -1.60 | -1.59 | -1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.20

- Top 1% of name-days: 400% of the gross P&L (19% of the absolute contributions); top 10 names: 204%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.40% against 0.70%).
- Against the market: long side 2.38% a year (Sharpe 0.45), short side -1.64% (Sharpe -0.32; positive = its names lagged the market); long share 319%. Raw: long 10.20%, short -9.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.10% | 0.05 | 0.23 |
| mid | -55% | -0.38% | -0.17 | 0.33 |
| high | 141% | 0.99% | 0.48 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.343% | 48.9% | 2014 |
| HDP@2014-12-12 |  | 0.192% | 27.3% | 797 |
| ILMN@2004-01-02 | ILMN | 0.168% | 24.0% | 2517 |
| VRTX@2004-01-02 | VRTX | 0.159% | 22.7% | 2517 |
| N@2007-12-20 |  | 0.150% | 21.4% | 1238 |
| SOLR@2008-07-24 |  | -0.147% | -20.9% | 185 |
| CARA@2014-01-31 | CARA | 0.146% | 20.7% | 915 |
| AFSI@2006-11-13 |  | 0.143% | 20.4% | 1484 |
| ARIA@2004-01-02 |  | 0.141% | 20.1% | 788 |
| BLUE@2013-06-19 | BLUE | 0.136% | 19.4% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00793 | 281.1% | 2.2296% | 31.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01152 | -92.8% | -1.0684% | -15.2% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01109 | 92.4% | 1.0254% | 14.6% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00846 | 110.5% | -0.9347% | -13.3% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01201 | 72.9% | 0.8748% | 12.5% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01385 | 61.9% | 0.8577% | 12.2% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01969 | -37.9% | -0.7467% | -10.7% |  |
| 2016-11-03 | AAC@2014-10-02 | AAC | 0.01377 | -50.9% | -0.7013% | -10.0% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.02037 | -34.3% | -0.6982% | -10.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.01054 | 65.4% | 0.6894% | 9.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 272% of the gross P&L (11% of the absolute contributions); top 10 names: 142%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.35% against 0.61%).
- Against the market: long side 2.33% a year (Sharpe 0.43), short side -1.69% (Sharpe -0.32; positive = its names lagged the market); long share 365%. Raw: long 10.16%, short -9.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.22% | -0.10 | 0.22 |
| mid | -55% | -0.33% | -0.14 | 0.33 |
| high | 190% | 1.17% | 0.54 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.308% | 50.4% | 941 |
| HDP@2014-12-12 |  | 0.208% | 34.0% | 651 |
| TLRY@2018-07-19 | TLRY | 0.200% | 32.6% | 52 |
| AFSI@2006-11-13 | AFSI | 0.147% | 24.0% | 1194 |
| N@2007-12-20 |  | 0.143% | 23.4% | 1233 |
| TCDA@2018-06-28 | TCDA | -0.138% | -22.6% | 257 |
| DATA@2013-05-17 | DATA | 0.138% | 22.5% | 383 |
| CUDA@2013-11-06 |  | -0.137% | -22.3% | 655 |
| ILMN@2004-01-02 | ILMN | 0.136% | 22.3% | 2269 |
| MLNX@2007-02-08 | MLNX | -0.134% | -21.8% | 426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00801 | 281.1% | 2.2517% | 36.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01369 | -92.8% | -1.2702% | -20.8% | yes |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.01387 | 72.9% | 1.0101% | 16.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00889 | 110.5% | -0.9825% | -16.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.01039 | 92.4% | 0.9601% | 15.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.01086 | -85.4% | -0.9271% | -15.2% | yes |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.02309 | -37.9% | -0.8755% | -14.3% |  |
| 2012-02-09 | IRBT@2005-11-09 | IRBT | 0.02215 | -34.3% | -0.7594% | -12.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01224 | 61.9% | 0.7578% | 12.4% |  |
| 2017-04-27 | SNCR@2006-06-15 | SNCR | 0.01629 | -46.0% | -0.7495% | -12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.20 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **71,157**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
