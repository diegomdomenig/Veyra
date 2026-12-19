# r2_an34_pt_against_price__ctrl_rev

Control: every revision with |dT| >= 0.03 and |gapP| >= 0.05, x = -sign(gapP) * (1 + min(|gapP|, 0.5) / 0.25) (reversal of the move since the old target, target direction ignored), DECAY 42.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.03 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 664% / 22% / -157% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -1.99 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0046 / -2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.61 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 8.5% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / -0.16% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | 0.19 |
| residual Sharpe after momentum and reversal | 0.19 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.16 |
| rank IC x 100 | -0.14 | -0.17 |
| IC t-stat | -1.99 | -1.96 |
| P&L t-stat, gross, unsmoothed | 0.18 | 0.62 |
| Sharpe, gross, best-net half-life | 0.02 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.10 |
| best-net half-life | 5 | 2 |
| style R² | 0.39 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.19** | -0.64 | 0.20 | 0.32 |
| unsmoothed (h0) | 0.06 | 0.19 | -0.64 | 0.20 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.17 | -0.04 | -0.08 | 0.05 | 0.09 | -0.57 | -0.08 | -0.22 | -0.20 | 0.24 | 0.24 | 0.22 | 0.16 | -0.16 | 0.39 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.06 | -1.93% | 2.00% | 15.9% |
| 2 | -0.26 | 0.05 | -1.35% | 1.37% | 10.9% |
| 5 | -0.25 | 0.02 | -1.24% | 1.07% | 8.5% |
| 10 | -0.29 | -0.07 | -1.43% | 0.84% | 6.7% |
| 20 | -0.42 | -0.24 | -2.12% | 0.65% | 5.2% |
| 40 | -0.63 | -0.47 | -3.02% | 0.50% | 4.0% |
| 60 | -0.65 | -0.50 | -3.08% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.12 | -0.12 | -0.13 | -0.12 | -0.15 | -0.18 | -0.16 | -0.15 | -0.16 | -0.20 | -0.22 | -0.20 | -0.20 | -0.20 | -0.20 | -0.20 | -0.18 | -0.15 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -1.04 | -1.55 | -1.04 | -1.55 | -0.71 | -1.00 |
| 2013 | -0.19 | -0.97 | -1.62 | -0.97 | -1.62 | -1.16 | -1.57 |
| 2014 | -0.15 | 0.40 | -0.07 | 0.40 | -0.07 | -0.24 | -0.52 |
| 2015 | -0.40 | -1.49 | -1.86 | -1.49 | -1.86 | -1.38 | -1.62 |
| 2016 | 0.01 | -0.08 | -0.45 | -0.08 | -0.45 | 0.42 | 0.18 |
| 2017 | 0.29 | 1.28 | 0.98 | 1.28 | 0.98 | 1.93 | 1.72 |
| 2018 | 0.00 | 1.45 | 0.97 | 1.45 | 0.97 | 0.49 | 0.23 |
| 2019 | -0.16 | 0.51 | 0.02 | 0.51 | 0.02 | 0.65 | 0.36 |
| 2020 | -0.12 | 0.39 | 0.05 | 0.39 | 0.05 | -0.01 | -0.22 |
| 2021 | -0.50 | -0.06 | -0.56 | -0.06 | -0.56 | -0.20 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: 664% of the gross P&L (22% of the absolute contributions); top 10 names: -157%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.16% against 0.31%).
- Against the market: long side 0.49% a year (Sharpe 0.13), short side -0.20% (Sharpe -0.05; positive = its names lagged the market); long share 167%. Raw: long 8.03%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.10% | -0.06 | 0.11 |
| mid | 248% | 0.78% | 0.29 | 0.25 |
| high | -117% | -0.37% | -0.09 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.292% | 93.2% | 155 |
| FSLR@2006-11-17 | FSLR | -0.284% | -90.4% | 866 |
| OMER@2009-10-08 | OMER | -0.244% | -77.9% | 175 |
| BCEI@2011-12-15 |  | -0.237% | -75.5% | 595 |
| NVDA@2004-01-02 | NVDA | -0.233% | -74.3% | 1403 |
| MW@2004-01-02 | TLRD | 0.231% | 73.6% | 140 |
| PCYC@2004-01-02 | PCYC | -0.230% | -73.2% | 353 |
| P@2011-06-15 | P | 0.207% | 66.0% | 708 |
| FOSL@2004-01-02 | FOSL | 0.206% | 65.8% | 213 |
| GPRO@2014-06-26 | GPRO | -0.200% | -63.9% | 270 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02031 | -92.8% | 1.8838% | 60.1% | yes |
| 2017-03-09 | MW@2004-01-02 | TLRD | -0.04763 | -32.2% | 1.5347% | 49.0% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | 0.02673 | 44.9% | 1.1998% | 38.3% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | -0.04027 | 28.7% | -1.1557% | -36.9% |  |
| 2012-08-08 | DF@2004-01-02 | DF | -0.02795 | 40.6% | -1.1342% | -36.2% |  |
| 2017-02-17 | SPWRA@2008-09-30 | SPWR | 0.06698 | 16.7% | 1.1197% | 35.8% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.06854 | 16.2% | 1.1101% | 35.4% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01353 | 81.6% | -1.1036% | -35.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.01117 | 97.6% | 1.0909% | 34.8% |  |
| 2015-10-23 | P@2011-06-15 | P | -0.03059 | -35.4% | 1.0840% | 34.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.10 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **92,157**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
