# r2_an1_rc_quiet_signed__ctrl_all

Control: every rating change, no quiet filter.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.74 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 17% / 29% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.26% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.40 |
| residual Sharpe after momentum and reversal | 0.51 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.64 |
| rank IC x 100 | 0.10 | 0.14 |
| IC t-stat | 2.16 | 2.77 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.40 |
| Sharpe, gross, best-net half-life | 0.67 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.67 | **0.51** | 0.14 | 0.04 | 0.15 |
| unsmoothed (h0) | 0.42 | 0.48 | 0.09 | -0.10 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.04 | 0.01 | 0.10 | 0.02 | -0.10 | 0.37 | -0.12 | 0.12 | -0.00 | -0.20 | -0.11 | -0.11 | -0.08 | 0.10 | 0.23 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.87 | 0.42 | -2.18% | 2.97% | 23.6% |
| 2 | -0.68 | 0.27 | -1.55% | 1.92% | 15.2% |
| 5 | -0.53 | 0.27 | -1.10% | 1.41% | 11.2% |
| 10 | -0.35 | 0.33 | -0.66% | 1.04% | 8.2% |
| 20 | -0.09 | 0.47 | -0.16% | 0.73% | 5.8% |
| 40 | 0.13 | 0.60 | 0.21% | 0.54% | 4.3% |
| 60 | 0.24 | 0.67 | 0.41% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.12 | 0.11 | 0.10 | 0.12 | 0.12 | 0.11 | 0.11 | 0.09 | 0.09 | 0.13 | 0.13 | 0.12 | 0.10 | 0.09 | 0.09 | 0.13 | 0.11 | 0.05 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.17 | -0.28 | 0.64 | -0.88 | 0.17 | -0.28 |
| 2013 | 0.50 | 2.07 | 1.51 | 2.99 | 1.35 | 2.07 | 1.51 |
| 2014 | 0.24 | 2.12 | 1.63 | 1.12 | -0.45 | 2.12 | 1.63 |
| 2015 | 0.16 | 2.16 | 1.65 | 2.50 | 1.06 | 2.16 | 1.65 |
| 2016 | 0.10 | -1.40 | -1.81 | 0.61 | -0.77 | -1.40 | -1.81 |
| 2017 | -0.05 | 1.03 | 0.54 | -0.42 | -1.96 | 1.03 | 0.54 |
| 2018 | -0.13 | 0.18 | -0.30 | -1.30 | -2.76 | 0.18 | -0.30 |
| 2019 | 0.17 | 0.90 | 0.42 | 0.27 | -1.06 | 0.90 | 0.42 |
| 2020 | -0.03 | -1.31 | -1.66 | -1.03 | -1.93 | -1.31 | -1.66 |
| 2021 | 0.18 | 2.37 | 2.04 | 0.23 | -0.75 | 2.37 | 2.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.67

- Top 1% of name-days: -59% of the gross P&L (17% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.21% against 1.13%).
- Against the market: long side 0.82% a year (Sharpe 0.67), short side 0.26% (Sharpe 0.20; positive = its names lagged the market); long share 76%. Raw: long 8.70%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.34% | 0.51 | 0.18 |
| mid | 41% | 0.46% | 0.46 | 0.32 |
| high | 29% | 0.33% | 0.27 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.102% | 9.0% | 464 |
| AVII@2004-01-02 | SRPT | -0.086% | -7.7% | 2328 |
| XEC@2004-01-02 |  | 0.072% | 6.3% | 2475 |
| FB@2012-05-18 | FB | 0.064% | 5.7% | 2162 |
| BRY@2018-07-26 | BRY | -0.056% | -4.9% | 37 |
| SOLR@2008-07-24 |  | 0.050% | 4.4% | 472 |
| AMD@2004-01-02 | AMD | 0.047% | 4.2% | 1532 |
| CMG@2006-01-26 | CMG | 0.045% | 4.0% | 2517 |
| AR@2013-10-10 | AR | 0.045% | 4.0% | 1117 |
| VRX@2004-01-02 | BHC | 0.045% | 4.0% | 2511 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00388 | 199.7% | -0.7755% | -6.9% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01567 | 19.7% | -0.3095% | -2.7% |  |
| 2020-05-06 | BYND@2019-05-02 | BYND | -0.00969 | 26.0% | -0.2521% | -2.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00253 | -92.8% | 0.2351% | 2.1% | yes |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | 0.00614 | 36.7% | 0.2257% | 2.0% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.00724 | 29.6% | 0.2144% | 1.9% |  |
| 2021-06-08 | DPHC@2019-04-17 | RIDE | -0.01275 | -16.3% | 0.2075% | 1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00207 | 97.6% | -0.2018% | -1.8% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.00785 | 25.0% | 0.1962% | 1.7% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.00803 | -23.7% | -0.1900% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: -61% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.20% against 1.04%).
- Against the market: long side 1.18% a year (Sharpe 0.61), short side -0.13% (Sharpe -0.06; positive = its names lagged the market); long share 112%. Raw: long 9.06%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.24% | 0.21 | 0.15 |
| mid | 46% | 0.48% | 0.32 | 0.30 |
| high | 31% | 0.33% | 0.18 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RIMM@2004-01-02 | BB | 0.137% | 13.1% | 946 |
| APA@2004-01-02 | APA | -0.098% | -9.4% | 974 |
| VRX@2004-01-02 | BHC | 0.090% | 8.7% | 660 |
| RRC@2004-01-02 | RRC | -0.087% | -8.3% | 1162 |
| AMD@2004-01-02 | AMD | 0.080% | 7.7% | 719 |
| INFN@2007-06-07 | INFN | -0.078% | -7.4% | 653 |
| TRGP@2010-12-07 | TRGP | 0.078% | 7.4% | 1038 |
| SM@2004-01-02 | SM | -0.074% | -7.1% | 949 |
| PLAY@2014-10-10 | PLAY | -0.072% | -6.9% | 263 |
| ADNT@2016-10-31 | ADNT | 0.071% | 6.8% | 349 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00607 | 87.0% | -0.5283% | -5.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00448 | 106.0% | 0.4753% | 4.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00326 | 130.4% | -0.4245% | -4.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00212 | 199.7% | -0.4227% | -4.1% |  |
| 2019-09-05 | GIII@2004-01-02 | GIII | -0.01402 | 26.5% | -0.3720% | -3.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00416 | -87.3% | 0.3631% | 3.5% | yes |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00485 | 74.6% | -0.3621% | -3.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00425 | 83.4% | -0.3547% | -3.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00686 | -51.5% | 0.3530% | 3.4% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00753 | 46.6% | 0.3513% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.15 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **87,663**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
