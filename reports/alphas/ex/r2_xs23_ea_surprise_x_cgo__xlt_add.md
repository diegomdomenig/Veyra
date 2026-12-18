# r2_xs23_ea_surprise_x_cgo__xlt_add

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; additive with the clean CGO: zs(SURP) + zs(OW38 main score) among the live release names; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.91 / 0.60 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.99 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 16% / 9% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 4.25 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.10% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.59% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.62 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.71 | 0.49 |
| residual Sharpe after momentum and reversal | 0.91 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.70 |
| rank IC x 100 | 0.28 | 0.43 |
| IC t-stat | 4.25 | 4.77 |
| P&L t-stat, gross, unsmoothed | 2.10 | 1.44 |
| Sharpe, gross, best-net half-life | 0.93 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.93 | **0.91** | 0.21 | -0.02 | 0.29 |
| unsmoothed (h0) | 0.71 | 0.60 | 0.17 | 0.00 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.14 | -0.03 | 0.05 | -0.04 | -0.11 | 0.48 | 0.05 | 0.21 | 0.16 | -0.33 | -0.25 | -0.11 | -0.14 | 0.20 | 0.33 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.71 | -0.52% | 1.53% | 12.1% |
| 2 | -0.04 | 0.67 | -0.07% | 0.99% | 7.8% |
| 5 | 0.15 | 0.69 | 0.25% | 0.70% | 5.6% |
| 10 | 0.32 | 0.75 | 0.55% | 0.53% | 4.2% |
| 20 | 0.47 | 0.84 | 0.84% | 0.42% | 3.3% |
| 40 | 0.58 | 0.90 | 1.04% | 0.35% | 2.8% |
| 60 | 0.61 | 0.93 | 1.10% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.29 | 0.28 | 0.28 | 0.26 | 0.28 | 0.26 | 0.26 | 0.28 | 0.29 | 0.25 | 0.25 | 0.25 | 0.24 | 0.23 | 0.24 | 0.23 | 0.24 | 0.24 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.52 | 0.27 | 0.26 | -0.41 | 0.52 | 0.27 |
| 2013 | 0.18 | 1.08 | 0.64 | 0.79 | -0.60 | 1.08 | 0.64 |
| 2014 | 0.15 | 1.94 | 1.53 | 1.46 | -0.02 | 1.94 | 1.53 |
| 2015 | 0.62 | 2.28 | 1.95 | 2.13 | 0.98 | 2.28 | 1.95 |
| 2016 | 0.14 | -0.78 | -1.12 | -0.53 | -1.73 | -0.78 | -1.12 |
| 2017 | 0.20 | 1.14 | 0.80 | -0.08 | -1.24 | 1.14 | 0.80 |
| 2018 | 0.51 | 0.71 | 0.36 | 0.82 | -0.31 | 0.71 | 0.36 |
| 2019 | 0.00 | -0.11 | -0.46 | -1.15 | -2.20 | -0.11 | -0.46 |
| 2020 | 0.20 | 0.25 | -0.01 | 0.48 | -0.26 | 0.25 | -0.01 |
| 2021 | 0.80 | 2.80 | 2.53 | 2.82 | 1.97 | 2.80 | 2.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.93

- Top 1% of name-days: -0% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.73% against 1.67%).
- Against the market: long side 1.06% a year (Sharpe 1.04), short side 0.59% (Sharpe 0.39; positive = its names lagged the market); long share 64%. Raw: long 8.75%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.59% | 0.62 | 0.33 |
| mid | 37% | 0.61% | 0.58 | 0.32 |
| high | 28% | 0.46% | 0.43 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.076% | 4.6% | 1495 |
| NVAX@2004-01-02 | NVAX | 0.059% | 3.6% | 925 |
| GME@2004-01-02 | GME | 0.058% | 3.5% | 2099 |
| KERX@2004-01-02 | KERX | 0.057% | 3.4% | 983 |
| AVII@2004-01-02 | SRPT | -0.054% | -3.3% | 2221 |
| ARIA@2004-01-02 |  | 0.052% | 3.1% | 1108 |
| BF.B@2004-01-02 | BF.B | -0.052% | -3.1% | 2408 |
| ENPH@2012-03-30 | ENPH | -0.052% | -3.1% | 838 |
| KMX@2004-01-02 | KMX | 0.050% | 3.0% | 2397 |
| BCEI@2011-12-15 |  | -0.050% | -3.0% | 978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04272 | -15.2% | 0.6484% | 3.9% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05247 | 11.0% | -0.5769% | -3.5% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06023 | 7.6% | -0.4588% | -2.8% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06292 | -6.8% | 0.4279% | 2.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05742 | 7.3% | -0.4208% | -2.5% |  |
| 2012-06-11 | JOYG@2004-01-02 | JOY | 0.07426 | -4.9% | -0.3654% | -2.2% |  |
| 2012-06-25 | NAV@2004-01-02 | NAV | -0.06050 | -6.0% | 0.3650% | 2.2% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04881 | 7.3% | 0.3569% | 2.1% |  |
| 2012-07-11 | CIEN@2004-01-02 | CIEN | 0.04426 | -7.9% | -0.3486% | -2.1% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.04622 | 7.2% | -0.3327% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: -41% of the gross P&L (17% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.24% against 1.25%).
- Against the market: long side 1.03% a year (Sharpe 0.74), short side 0.21% (Sharpe 0.12; positive = its names lagged the market); long share 83%. Raw: long 8.72%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.10% | 0.10 | 0.32 |
| mid | 49% | 0.61% | 0.55 | 0.31 |
| high | 43% | 0.53% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.137% | 11.0% | 1577 |
| CLVS@2011-11-16 | CLVS | 0.101% | 8.1% | 1131 |
| SM@2004-01-02 | SM | 0.087% | 7.0% | 1654 |
| NAV@2004-01-02 |  | 0.084% | 6.8% | 1835 |
| KMX@2004-01-02 | KMX | 0.069% | 5.5% | 1905 |
| BCEI@2011-12-15 |  | -0.066% | -5.3% | 808 |
| CIEN@2004-01-02 | CIEN | 0.064% | 5.1% | 1908 |
| ATI@2004-01-02 | ATI | -0.057% | -4.6% | 1743 |
| SIG@2004-11-16 | SIG | 0.048% | 3.9% | 1773 |
| RAD@2004-01-02 | RAD | 0.045% | 3.6% | 1123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.07879 | 7.3% | -0.5774% | -4.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06641 | 7.6% | -0.5059% | -4.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00346 | 146.0% | 0.5057% | 4.1% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.08369 | 5.7% | -0.4766% | -3.8% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06273 | -6.8% | 0.4266% | 3.4% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02795 | -15.2% | 0.4242% | 3.4% |  |
| 2012-06-12 | NAV@2004-01-02 | NAV | -0.07316 | -5.5% | 0.4048% | 3.2% |  |
| 2012-06-27 | FNSR@2004-01-02 | FNSR | -0.08230 | 4.6% | -0.3804% | -3.1% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03170 | 11.0% | -0.3485% | -2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00290 | 120.1% | -0.3481% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.30 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **59,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
