# r2_al62_tech_peer_momentum__small

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, all peers; names in the lower half of the universe by 63-session dollar volume only.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 15% / 69% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.65 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 5.4% |
| cost-model cost a year | 3.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / -0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.35 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.13 | 0.08 |
| residual Sharpe after momentum and reversal | 0.28 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.33 |
| rank IC x 100 | -0.10 | -0.19 |
| IC t-stat | -0.65 | -1.14 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.27 |
| Sharpe, gross, best-net half-life | 0.38 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.28** | 0.22 | 0.02 | 0.06 |
| unsmoothed (h0) | 0.13 | 0.20 | 0.05 | -0.12 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | 0.13 | -0.04 | 0.03 | 0.07 | 0.23 | -0.01 | 0.10 | 0.02 | -0.14 | -0.10 | -0.16 | -0.08 | 0.12 | 0.08 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | 0.13 | -3.73% | 3.97% | 31.5% |
| 2 | -0.56 | -0.02 | -2.19% | 1.89% | 15.0% |
| 5 | -0.40 | 0.02 | -1.55% | 1.38% | 11.0% |
| 10 | -0.17 | 0.19 | -0.64% | 1.12% | 8.9% |
| 20 | 0.01 | 0.31 | 0.04% | 0.91% | 7.2% |
| 40 | 0.01 | 0.27 | 0.06% | 0.75% | 6.0% |
| 60 | 0.15 | 0.38 | 0.60% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.13 | -0.22 | -0.14 | -0.21 | -0.15 | -0.16 | -0.18 | -0.14 | -0.19 | -0.23 | -0.13 | -0.11 | 0.02 | 0.02 | -0.01 | -0.03 | -0.04 | 0.04 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 0.55 | 0.30 | 1.55 | 0.26 | 0.55 | 0.30 |
| 2013 | 0.11 | 2.07 | 1.78 | 2.10 | 0.84 | 2.07 | 1.78 |
| 2014 | 0.27 | -0.72 | -1.03 | 0.91 | -0.26 | -0.72 | -1.03 |
| 2015 | 0.01 | 1.18 | 0.97 | 0.15 | -0.96 | 1.18 | 0.97 |
| 2016 | -0.98 | -0.92 | -1.17 | -1.59 | -2.65 | -0.92 | -1.17 |
| 2017 | -0.06 | -0.03 | -0.25 | -0.32 | -1.46 | -0.03 | -0.25 |
| 2018 | 0.62 | 0.54 | 0.31 | 0.76 | -0.35 | 0.54 | 0.31 |
| 2019 | -0.73 | 0.31 | 0.04 | -0.22 | -1.26 | 0.31 | 0.04 |
| 2020 | -0.52 | 0.66 | 0.50 | -0.76 | -1.61 | 0.66 | 0.50 |
| 2021 | -0.45 | 0.25 | 0.03 | -0.35 | -1.57 | 0.25 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: 124% of the gross P&L (15% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.46% against 1.53%).
- Against the market: long side 2.16% a year (Sharpe 0.47), short side -0.66% (Sharpe -0.17; positive = its names lagged the market); long share 144%. Raw: long 10.04%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 1.63% | 0.58 | 0.53 |
| mid | -4% | -0.06% | -0.02 | 0.45 |
| high | -2% | -0.04% | -0.04 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.332% | 21.6% | 1268 |
| TROX@2012-06-18 | TROX | 0.288% | 18.8% | 1340 |
| IMMU@2004-01-02 | IMMU | 0.238% | 15.5% | 669 |
| MODI@2004-01-02 | MOD | 0.204% | 13.3% | 2025 |
| ARVN@2018-09-27 | ARVN | -0.176% | -11.5% | 336 |
| IDIX@2004-07-22 | IDIX | 0.163% | 10.7% | 207 |
| ASTE@2004-01-02 | ASTE | 0.158% | 10.3% | 2517 |
| DVAX@2004-02-19 | DVAX | -0.151% | -9.9% | 976 |
| JAKK@2004-01-02 | JAKK | 0.151% | 9.8% | 269 |
| GERN@2004-01-02 | GERN | -0.144% | -9.4% | 78 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00765 | 230.9% | 1.7656% | 11.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01305 | 98.0% | 1.2788% | 8.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01242 | 99.8% | 1.2396% | 8.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00651 | 168.1% | 1.0944% | 7.1% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | 0.02669 | 40.0% | 1.0670% | 7.0% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.01919 | -54.2% | -1.0392% | -6.8% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.01089 | 95.1% | -1.0347% | -6.8% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | -0.01510 | 64.0% | -0.9660% | -6.3% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.01287 | 72.7% | -0.9349% | -6.1% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.01469 | -62.9% | -0.9241% | -6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 286% of the gross P&L (12% of the absolute contributions); top 10 names: 160%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.08% against 0.49%).
- Against the market: long side 1.79% a year (Sharpe 0.44), short side -1.26% (Sharpe -0.32; positive = its names lagged the market); long share 338%. Raw: long 9.65%, short -9.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.23% | 0.08 | 0.63 |
| mid | 53% | 0.26% | 0.11 | 0.37 |
| high | 0% | 0.00% | 0.36 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.321% | 64.9% | 297 |
| SGMS@2004-01-02 | SGMS | -0.312% | -63.1% | 1782 |
| AVAV@2007-01-23 | AVAV | 0.212% | 42.9% | 2455 |
| EDIT@2016-02-03 | EDIT | 0.195% | 39.5% | 437 |
| PBYI@2012-10-19 | PBYI | 0.189% | 38.2% | 674 |
| GTI@2004-01-02 |  | 0.173% | 34.9% | 669 |
| ITCI@2014-01-31 | ITCI | 0.170% | 34.3% | 1395 |
| CTMX@2015-10-08 | CTMX | -0.166% | -33.5% | 945 |
| MGNX@2013-10-10 | MGNX | 0.162% | 32.8% | 1648 |
| CRR@2004-01-02 | CRR | -0.154% | -31.2% | 456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00787 | 281.1% | 2.2133% | 44.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00525 | 230.9% | 1.2124% | 24.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00970 | 120.1% | 1.1649% | 23.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00518 | 193.5% | 1.0028% | 20.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00797 | 119.6% | -0.9535% | -19.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00567 | 145.0% | -0.8217% | -16.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00580 | 130.0% | -0.7540% | -15.3% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00854 | -82.8% | 0.7076% | 14.3% | yes |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00867 | 78.7% | -0.6821% | -13.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00543 | 121.7% | -0.6605% | -13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.10 | nan |

## Trials

Trials in this window, every evaluation counted: **59,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
