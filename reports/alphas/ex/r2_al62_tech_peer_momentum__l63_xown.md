# r2_al62_tech_peer_momentum__l63_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 63, all peers, residual on the company's own summed return over the same 63 sessions.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.55 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.65 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 13% / 47% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.07 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.43% / -0.94% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.43 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.34 | 0.17 |
| residual Sharpe after momentum and reversal | 0.55 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.43 |
| rank IC x 100 | 0.09 | 0.01 |
| IC t-stat | 0.76 | 0.11 |
| P&L t-stat, gross, unsmoothed | 1.07 | 0.51 |
| Sharpe, gross, best-net half-life | 0.62 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.18 |
| best-net half-life | 40 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.62 | **0.55** | 0.13 | -0.01 | 0.06 |
| unsmoothed (h0) | 0.34 | 0.31 | 0.09 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.16 | -0.05 | 0.05 | 0.00 | 0.24 | 0.01 | 0.12 | 0.02 | -0.15 | -0.13 | -0.21 | -0.16 | 0.15 | 0.11 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.34 | -1.71% | 2.29% | 18.2% |
| 2 | -0.20 | 0.34 | -0.49% | 1.05% | 8.4% |
| 5 | -0.05 | 0.37 | -0.11% | 0.75% | 6.0% |
| 10 | 0.07 | 0.43 | 0.18% | 0.60% | 4.8% |
| 20 | 0.23 | 0.54 | 0.56% | 0.51% | 4.0% |
| 40 | 0.34 | 0.62 | 0.82% | 0.44% | 3.5% |
| 60 | 0.32 | 0.58 | 0.80% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.12 | 0.12 | 0.11 | 0.13 | 0.12 | 0.09 | 0.10 | 0.13 | 0.13 | 0.16 | 0.17 | 0.17 | 0.14 | 0.11 | 0.09 | 0.08 | 0.10 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.70 | 0.37 | -0.18 | -1.57 | 0.70 | 0.37 |
| 2013 | 0.30 | 1.33 | 1.01 | 1.57 | 0.35 | 1.33 | 1.01 |
| 2014 | 0.40 | 0.24 | -0.06 | 0.99 | -0.07 | 0.24 | -0.06 |
| 2015 | 0.28 | 0.84 | 0.62 | 0.50 | -0.43 | 0.84 | 0.62 |
| 2016 | -0.43 | 0.16 | -0.16 | -0.58 | -1.67 | 0.16 | -0.16 |
| 2017 | -0.39 | -0.60 | -0.90 | -0.91 | -2.21 | -0.60 | -0.90 |
| 2018 | 0.49 | 1.20 | 0.93 | 0.07 | -0.90 | 1.20 | 0.93 |
| 2019 | -0.08 | 0.42 | 0.09 | 0.50 | -0.72 | 0.42 | 0.09 |
| 2020 | 0.41 | 0.77 | 0.53 | 1.38 | 0.61 | 0.77 | 0.53 |
| 2021 | -0.14 | 0.98 | 0.72 | -0.23 | -1.34 | 0.98 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.62

- Top 1% of name-days: 67% of the gross P&L (13% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.51% against 1.51%).
- Against the market: long side 2.43% a year (Sharpe 0.81), short side -0.94% (Sharpe -0.38; positive = its names lagged the market); long share 163%. Raw: long 10.30%, short -8.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.21% | 0.92 | 0.26 |
| mid | -25% | -0.37% | -0.28 | 0.30 |
| high | 44% | 0.67% | 0.53 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TROX@2012-06-18 | TROX | 0.119% | 7.9% | 1342 |
| TDSC@2004-01-02 | DDD | 0.109% | 7.2% | 2434 |
| SPWRA@2008-09-30 | SPWR | 0.101% | 6.7% | 2331 |
| INHX@2004-06-04 |  | -0.097% | -6.4% | 40 |
| WATT@2014-03-28 | WATT | 0.086% | 5.7% | 669 |
| PBYI@2012-10-19 | PBYI | 0.081% | 5.4% | 1911 |
| AVAV@2007-01-23 | AVAV | 0.078% | 5.2% | 2517 |
| ASTE@2004-01-02 | ASTE | 0.076% | 5.0% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.075% | 5.0% | 1424 |
| LRCX@2004-01-02 | LRCX | 0.075% | 4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00655 | 140.1% | -0.9179% | -6.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00296 | 230.9% | 0.6824% | 4.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00361 | 168.1% | 0.6061% | 4.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00303 | 199.7% | -0.6055% | -4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00191 | 295.4% | 0.5648% | 3.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00281 | 171.6% | -0.4824% | -3.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00162 | 281.1% | -0.4567% | -3.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00454 | 97.6% | 0.4435% | 2.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00495 | 87.3% | -0.4322% | -2.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00339 | 120.1% | -0.4074% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: 125% of the gross P&L (12% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.84% against 0.82%).
- Against the market: long side 1.65% a year (Sharpe 0.57), short side -0.82% (Sharpe -0.32; positive = its names lagged the market); long share 197%. Raw: long 9.50%, short -8.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.61% | 0.51 | 0.25 |
| mid | -38% | -0.32% | -0.24 | 0.30 |
| high | 64% | 0.53% | 0.43 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.107% | 13.0% | 2331 |
| PBYI@2012-10-19 | PBYI | 0.106% | 12.9% | 1911 |
| AVII@2004-01-02 | SRPT | -0.080% | -9.7% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.077% | 9.3% | 924 |
| AVAV@2007-01-23 | AVAV | 0.076% | 9.3% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.068% | -8.3% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.064% | 7.8% | 1449 |
| TROX@2012-06-18 | TROX | 0.063% | 7.7% | 1342 |
| DBD@2004-01-02 | DBD | 0.063% | 7.6% | 1932 |
| UBNT@2011-10-14 | UI | -0.063% | -7.6% | 2184 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00219 | 295.4% | 0.6481% | 7.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00217 | 230.9% | 0.5016% | 6.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00354 | 140.1% | -0.4964% | -6.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00296 | 145.0% | -0.4296% | -5.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00396 | -84.5% | -0.3345% | -4.1% | yes |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00380 | 84.4% | 0.3208% | 3.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00312 | 97.6% | 0.3049% | 3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00173 | 168.1% | 0.2908% | 3.5% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00345 | -82.8% | 0.2858% | 3.5% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00294 | 95.1% | -0.2790% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.15 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **55,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
