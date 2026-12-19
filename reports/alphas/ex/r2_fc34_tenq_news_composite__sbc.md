# r2_fc34_tenq_news_composite__sbc

Component alone: -SUR(sbc_q / revenue_q) clipped +-3, residualised each session (OLS) on the release's eps_sue and revenue_sue over names whose 10-Q became usable in the last 63 sessions; DECAY 20; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.15 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 14% / 730% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.40 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0017 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.76 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / -0.80% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.11 |
| residual Sharpe after momentum and reversal | 0.22 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.17 |
| rank IC x 100 | -0.06 | -0.06 |
| IC t-stat | -1.40 | -1.22 |
| P&L t-stat, gross, unsmoothed | -0.76 | -0.38 |
| Sharpe, gross, best-net half-life | 0.02 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **0.22** | -0.09 | -0.04 | 0.09 |
| unsmoothed (h0) | -0.22 | -0.10 | -0.07 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.10 | -0.03 | 0.03 | 0.04 | -0.28 | 0.11 | -0.35 | 0.04 | 0.15 | 0.16 | 0.15 | 0.18 | -0.00 | 0.19 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.56 | -0.22 | -4.05% | 3.25% | 25.8% |
| 2 | -1.32 | -0.31 | -3.03% | 2.08% | 16.5% |
| 5 | -0.94 | -0.16 | -1.84% | 1.29% | 10.2% |
| 10 | -0.79 | -0.08 | -1.20% | 0.83% | 6.6% |
| 20 | -0.56 | -0.01 | -0.81% | 0.54% | 4.3% |
| 40 | -0.45 | -0.01 | -0.67% | 0.41% | 3.3% |
| 60 | -0.39 | 0.02 | -0.59% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.08 | -0.11 | -0.10 | -0.09 | -0.09 | -0.07 | -0.07 | -0.04 | -0.02 | -0.07 | -0.08 | -0.06 | -0.05 | -0.04 | -0.04 | -0.07 | -0.06 | -0.05 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.48 | 0.15 | 0.22 | -0.96 | 0.48 | 0.15 |
| 2013 | -0.03 | 0.67 | 0.16 | -1.35 | -3.10 | 0.67 | 0.16 |
| 2014 | -0.10 | 1.88 | 1.39 | -1.34 | -3.00 | 1.88 | 1.39 |
| 2015 | -0.03 | -0.46 | -0.97 | -0.23 | -1.99 | -0.46 | -0.97 |
| 2016 | -0.20 | 0.91 | 0.44 | -0.79 | -2.15 | 0.91 | 0.44 |
| 2017 | 0.09 | 0.01 | -0.47 | -0.23 | -1.80 | 0.01 | -0.47 |
| 2018 | -0.21 | -2.70 | -3.17 | -1.15 | -2.46 | -2.70 | -3.17 |
| 2019 | -0.10 | -1.22 | -1.59 | 0.19 | -1.09 | -1.22 | -1.59 |
| 2020 | 0.01 | -0.62 | -1.00 | 0.83 | -0.10 | -0.62 | -1.00 |
| 2021 | -0.03 | 1.13 | 0.82 | 0.63 | -0.72 | 1.13 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: -86% of the gross P&L (14% of the absolute contributions); top 10 names: 730%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.22% against 0.03%).
- Against the market: long side 0.82% a year (Sharpe 0.61), short side -0.80% (Sharpe -0.53; positive = its names lagged the market); long share 5656%. Raw: long 8.69%, short -8.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -671% | -0.21% | -0.26 | 0.29 |
| mid | -1507% | -0.47% | -0.52 | 0.32 |
| high | 2278% | 0.71% | 0.75 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.147% | 469.5% | 2085 |
| GILD@2004-01-02 | GILD | 0.073% | 234.9% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.067% | 214.3% | 912 |
| TASR@2004-01-02 | AXON | -0.062% | -199.4% | 2052 |
| MCO@2004-01-02 | MCO | 0.055% | 176.4% | 2517 |
| NIHD@2004-01-02 | NIHD | -0.052% | -167.7% | 420 |
| AMPw@2005-09-15 | AMP | 0.052% | 165.7% | 2517 |
| RNG@2013-09-27 | RNG | -0.052% | -164.9% | 1471 |
| FLS@2004-01-02 | FLS | 0.049% | 157.9% | 2517 |
| GKOS@2015-06-25 | GKOS | -0.049% | -156.3% | 1042 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00349 | 134.8% | 0.4701% | 150.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00349 | 92.7% | 0.3238% | 103.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00169 | 168.1% | -0.2842% | -91.0% |  |
| 2012-05-07 | CTSH@2004-01-02 | CTSH | -0.01405 | -19.2% | 0.2695% | 86.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00258 | 103.9% | 0.2686% | 86.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00179 | 130.4% | 0.2333% | 74.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00341 | 67.9% | 0.2316% | 74.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00223 | -92.8% | 0.2065% | 66.2% | yes |
| 2012-04-02 | AVP@2004-01-02 | AVP | 0.01181 | 17.3% | 0.2037% | 65.3% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00337 | 59.9% | -0.2021% | -64.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 31% of the gross P&L (19% of the absolute contributions); top 10 names: 111%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.63% against -0.58%).
- Against the market: long side 0.08% a year (Sharpe 0.03), short side -0.66% (Sharpe -0.26; positive = its names lagged the market); long share -13%. Raw: long 6.68%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | -0.27% | -0.17 | 0.24 |
| mid | 32% | -0.18% | -0.10 | 0.27 |
| high | 22% | -0.12% | -0.08 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| JCP@2004-01-02 | JCP | -0.188% | 32.5% | 374 |
| PAY@2005-04-29 | PAY | -0.169% | 29.3% | 432 |
| URBN@2004-01-02 | URBN | -0.153% | 26.5% | 624 |
| MU@2004-01-02 | MU | -0.148% | 25.5% | 642 |
| ARUN@2007-03-27 | ARUN | -0.147% | 25.5% | 187 |
| GIS@2004-01-02 | GIS | 0.143% | -24.7% | 615 |
| FUL@2004-01-02 | FUL | 0.139% | -24.1% | 338 |
| PLAY@2014-10-10 | PLAY | 0.133% | -22.9% | 288 |
| METH@2004-01-09 | MEI | -0.130% | 22.5% | 325 |
| GES@2004-01-02 | GES | -0.123% | 21.3% | 727 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.05183 | -19.2% | -0.9976% | 17.3% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.03310 | 24.8% | -0.8212% | 14.2% |  |
| 2021-06-21 | RAVN@2004-01-02 | RAVN | 0.01264 | 49.3% | 0.6229% | -10.8% |  |
| 2020-04-06 | GES@2004-01-02 | GES | -0.02902 | 18.4% | -0.5334% | 9.2% |  |
| 2012-09-20 | JCP@2004-01-02 | JCP | -0.04720 | -11.2% | 0.5289% | -9.2% |  |
| 2020-04-07 | GES@2004-01-02 | GES | -0.03194 | 15.7% | -0.5002% | 8.7% |  |
| 2020-04-17 | GES@2004-01-02 | GES | -0.04095 | 12.0% | -0.4911% | 8.5% |  |
| 2021-01-29 | AGYS@2004-01-02 | AGYS | -0.06611 | -7.4% | 0.4892% | -8.5% |  |
| 2014-06-13 | EXPR@2010-05-13 | EXPR | -0.02104 | 21.4% | -0.4503% | 7.8% |  |
| 2020-12-22 | GME@2004-01-02 | GME | 0.01778 | 25.3% | 0.4498% | -7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.02 | -0.09 |

## Trials

Trials in this window, every evaluation counted: **83,106**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
