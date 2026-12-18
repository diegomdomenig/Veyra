# r2_pr58_liq_shock__dv63_xpx_half_s

__dv63_xpx in the less liquid half only (ranks 1,001-2,000).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.05 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 13% / 12% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.04 |
| IC t-stat (Newey-West, 10 lags) | 3.10 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.54 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.89% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.88 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 1.00 | 0.80 |
| residual Sharpe after momentum and reversal | 1.01 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.86 |
| rank IC x 100 | 0.18 | 0.13 |
| IC t-stat | 3.10 | 2.15 |
| P&L t-stat, gross, unsmoothed | 3.04 | 2.36 |
| Sharpe, gross, best-net half-life | 0.97 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.54 |
| best-net half-life | 60 | 20 |
| style R² | 0.13 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.00 | **1.01** | 0.04 | -0.03 | 0.01 |
| unsmoothed (h0) | 1.00 | 1.01 | 0.04 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | -0.06 | 0.01 | 0.06 | -0.08 | 0.18 | 0.05 | 0.09 | 0.28 | 0.00 | -0.01 | -0.03 | -0.03 | -0.01 | 0.13 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.43 | 1.00 | 0.78% | 0.76% | 6.0% |
| 2 | 0.54 | 1.00 | 0.96% | 0.55% | 4.4% |
| 5 | 0.58 | 1.00 | 1.01% | 0.48% | 3.8% |
| 10 | 0.59 | 0.99 | 1.02% | 0.44% | 3.5% |
| 20 | 0.60 | 0.97 | 1.03% | 0.39% | 3.1% |
| 40 | 0.62 | 0.97 | 1.07% | 0.36% | 2.9% |
| 60 | 0.63 | 0.97 | 1.11% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 | 0.18 | 0.19 | 0.17 | 0.16 | 0.15 | 0.14 | 0.16 | 0.17 | 0.16 | 0.17 | 0.16 | 0.17 | 0.18 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.58 | 0.03 | 0.50 | -0.20 | 1.19 | 0.80 |
| 2013 | 0.10 | 0.02 | -0.57 | 0.14 | -0.61 | 0.96 | 0.53 |
| 2014 | 0.28 | 1.39 | 0.86 | 1.42 | 0.77 | 0.93 | 0.60 |
| 2015 | 0.14 | 1.22 | 0.75 | 1.22 | 0.65 | 0.60 | 0.25 |
| 2016 | 0.18 | 0.38 | -0.13 | 0.30 | -0.33 | 0.94 | 0.56 |
| 2017 | 0.23 | 2.35 | 1.83 | 2.34 | 1.67 | 1.36 | 1.02 |
| 2018 | 0.09 | 0.91 | 0.43 | 0.99 | 0.40 | 0.70 | 0.35 |
| 2019 | 0.01 | 0.66 | 0.17 | 0.52 | -0.07 | 0.93 | 0.56 |
| 2020 | 0.25 | 1.37 | 0.98 | 1.34 | 0.87 | 1.04 | 0.73 |
| 2021 | 0.47 | 1.08 | 0.77 | 1.15 | 0.77 | 1.18 | 0.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.00

- Top 1% of name-days: 12% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.78% against 1.76%).
- Against the market: long side 0.90% a year (Sharpe 0.51), short side 0.87% (Sharpe 0.43; positive = its names lagged the market); long share 51%. Raw: long 8.77%, short -7.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.83% | 0.46 | 0.66 |
| mid | 54% | 0.95% | 0.78 | 0.34 |
| high | -1% | -0.02% | -0.59 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DXPE@2004-01-02 | DXPE | 0.054% | 3.1% | 2160 |
| ICPT@2012-10-11 | ICPT | 0.050% | 2.8% | 597 |
| KRA@2009-12-17 | KRA | 0.050% | 2.8% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.049% | -2.8% | 2517 |
| GPRE@2006-03-15 | GPRE | 0.047% | 2.7% | 1867 |
| TGI@2004-01-02 | TGI | 0.047% | 2.7% | 1970 |
| UEIC@2004-01-02 | UEIC | 0.045% | 2.5% | 2433 |
| UBNT@2011-10-14 | UI | -0.041% | -2.3% | 2139 |
| ADMS@2014-04-10 | ADMS | 0.041% | 2.3% | 818 |
| CPS@2013-10-17 | CPS | -0.039% | -2.2% | 1427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00256 | 168.1% | -0.4309% | -2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00151 | 281.1% | 0.4236% | 2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00174 | 230.9% | -0.4012% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00196 | 172.2% | 0.3377% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00161 | 193.5% | 0.3115% | 1.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00214 | 130.4% | 0.2790% | 1.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00220 | 109.7% | -0.2418% | -1.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00214 | 112.4% | -0.2405% | -1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00192 | 119.6% | 0.2298% | 1.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00212 | 96.0% | 0.2033% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.00

- Top 1% of name-days: 11% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 1.82% against 1.78%).
- Against the market: long side 0.89% a year (Sharpe 0.51), short side 0.90% (Sharpe 0.45; positive = its names lagged the market); long share 50%. Raw: long 8.76%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.83% | 0.45 | 0.66 |
| mid | 55% | 0.98% | 0.80 | 0.34 |
| high | -1% | -0.03% | -0.70 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.057% | 3.2% | 302 |
| DXPE@2004-01-02 | DXPE | 0.054% | 3.0% | 2160 |
| KRA@2009-12-17 | KRA | 0.051% | 2.9% | 2517 |
| WRLD@2004-01-02 | WRLD | -0.049% | -2.7% | 2517 |
| TGI@2004-01-02 | TGI | 0.049% | 2.7% | 1503 |
| GPRE@2006-03-15 | GPRE | 0.046% | 2.6% | 1597 |
| UEIC@2004-01-02 | UEIC | 0.045% | 2.5% | 2433 |
| ADMS@2014-04-10 | ADMS | 0.042% | 2.4% | 792 |
| TK@2004-01-02 | TK | 0.041% | 2.3% | 1591 |
| WATT@2014-03-28 | WATT | -0.039% | -2.2% | 600 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00164 | 281.1% | 0.4616% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00269 | 168.1% | -0.4517% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00170 | 230.9% | -0.3918% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00197 | 172.2% | 0.3387% | 1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00161 | 193.5% | 0.3110% | 1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00230 | 130.4% | 0.3003% | 1.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00218 | 109.7% | -0.2389% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00210 | 112.4% | -0.2357% | -1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00193 | 119.6% | 0.2312% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00167 | 121.7% | 0.2034% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | -0.01 | -0.66 |

## Trials

Trials in this window, every evaluation counted: **37,830**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
