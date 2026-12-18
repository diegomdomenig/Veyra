# r2_al62_tech_peer_momentum__l1_1530_xown_large

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; the partial day, all peers, residual on own; names in the upper half of the universe by 63-session dollar volume.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 12% / 33% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.00 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -1.62 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 18.6% |
| cost-model cost a year | 7.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.65% / -1.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 21% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.82 |
| residual Sharpe after momentum and reversal | 0.67 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.78 |
| rank IC x 100 | 0.27 | 0.28 |
| IC t-stat | 1.99 | 1.96 |
| P&L t-stat, gross, unsmoothed | 2.15 | 2.58 |
| Sharpe, gross, best-net half-life | 0.44 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.67** | 0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.70 | 0.67 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.04 | 0.01 | 0.02 | -0.04 | 0.13 | 0.08 | 0.10 | 0.03 | -0.05 | -0.08 | -0.06 | -0.09 | 0.06 | 0.03 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.00 | 0.70 | -15.43% | 16.98% | 134.7% |
| 2 | -3.12 | 0.59 | -8.58% | 9.95% | 79.0% |
| 5 | -2.10 | 0.38 | -5.94% | 6.76% | 53.6% |
| 10 | -1.53 | 0.23 | -4.50% | 4.94% | 39.2% |
| 20 | -0.97 | 0.27 | -3.04% | 3.65% | 28.9% |
| 40 | -0.45 | 0.41 | -1.57% | 2.74% | 21.8% |
| 60 | -0.27 | 0.44 | -0.99% | 2.35% | 18.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.03 | -0.05 | -0.04 | 0.19 | -0.15 | 0.05 | 0.04 | -0.07 | 0.01 | -0.11 | -0.00 | -0.14 | -0.20 | 0.07 | -0.14 | 0.06 | 0.06 | 0.05 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 0.61 | -6.69 | 0.61 | -6.69 | 1.07 | 0.44 |
| 2013 | 0.49 | 1.84 | -5.90 | 1.84 | -5.90 | 0.49 | -0.58 |
| 2014 | 0.52 | 1.40 | -5.13 | 1.40 | -5.13 | 0.65 | 0.15 |
| 2015 | -0.34 | -0.76 | -8.02 | -0.76 | -8.02 | -0.07 | -0.85 |
| 2016 | -0.03 | 0.38 | -6.57 | 0.38 | -6.57 | -0.46 | -1.50 |
| 2017 | 0.52 | 1.42 | -6.21 | 1.42 | -6.21 | 1.45 | 0.48 |
| 2018 | 0.56 | 1.10 | -6.74 | 1.10 | -6.74 | 0.31 | -0.48 |
| 2019 | 0.51 | 1.66 | -6.18 | 1.66 | -6.18 | 0.48 | -0.13 |
| 2020 | -0.06 | 0.79 | -3.83 | 0.79 | -3.83 | 0.68 | 0.02 |
| 2021 | -0.25 | -0.91 | -6.88 | -0.91 | -6.88 | -0.45 | -1.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 23% of the gross P&L (12% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.67% against 1.79%).
- Against the market: long side 1.91% a year (Sharpe 0.57), short side -0.12% (Sharpe -0.04; positive = its names lagged the market); long share 107%. Raw: long 9.80%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 54% | 0.97% | 0.69 | 0.26 |
| high | 46% | 0.82% | 0.42 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.261% | 14.6% | 1237 |
| ALGN@2004-01-02 | ALGN | 0.120% | 6.7% | 2187 |
| IPGP@2006-12-13 | IPGP | 0.120% | 6.7% | 2218 |
| BC@2004-01-02 | BC | -0.100% | -5.6% | 1593 |
| VRX@2004-01-02 | BHC | 0.100% | 5.6% | 2348 |
| ACAD@2004-05-27 | ACAD | 0.097% | 5.4% | 2006 |
| BA@2004-01-02 | BA | -0.093% | -5.2% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.093% | 5.2% | 920 |
| WHR@2004-01-02 | WHR | -0.093% | -5.2% | 2415 |
| TRMB@2004-01-02 | TRMB | 0.092% | 5.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00442 | 295.4% | 1.3057% | 7.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00595 | -84.5% | 0.5033% | 2.8% | yes |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00539 | 72.9% | 0.3926% | 2.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00521 | 73.9% | -0.3848% | -2.1% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00623 | 57.2% | -0.3564% | -2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00315 | 112.2% | -0.3530% | -2.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00344 | 98.0% | 0.3368% | 1.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00239 | 140.1% | 0.3355% | 1.9% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | 0.00816 | 39.2% | 0.3194% | 1.8% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | 0.00565 | 54.5% | 0.3077% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.60 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **56,338**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
