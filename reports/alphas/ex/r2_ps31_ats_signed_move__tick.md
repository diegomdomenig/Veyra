# r2_ps31_ats_signed_move__tick

PS31 main with the tick summary's mean continuous regular-hours trade size (auctions excluded) times the session VWAP.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 122% / 12% / 44% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.03 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -1.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.66 |
| Sharpe, net, traded one session later | -0.76 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -1.37% |
| daily turnover | 11.4% |
| cost-model cost a year | 4.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.41 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.38 | 0.31 |
| residual Sharpe after momentum and reversal | 0.43 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.22 |
| rank IC x 100 | -0.05 | -0.11 |
| IC t-stat | -1.03 | -1.89 |
| P&L t-stat, gross, unsmoothed | 1.10 | 0.93 |
| Sharpe, gross, best-net half-life | 0.18 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.74 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.37 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.43** | 0.02 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.38 | 0.43 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | 0.38 | -0.04 | -0.05 | 0.18 | 0.46 | -0.10 | 0.18 | 0.10 | -0.24 | -0.16 | -0.27 | -0.17 | 0.23 | 0.37 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.66 | 0.38 | -10.33% | 10.54% | 83.6% |
| 2 | -4.59 | 0.33 | -5.96% | 6.14% | 48.7% |
| 5 | -3.10 | 0.25 | -4.18% | 4.27% | 33.9% |
| 10 | -2.25 | 0.17 | -3.15% | 3.14% | 24.9% |
| 20 | -1.58 | 0.10 | -2.38% | 2.29% | 18.1% |
| 40 | -0.98 | 0.16 | -1.66% | 1.69% | 13.4% |
| 60 | -0.74 | 0.18 | -1.37% | 1.44% | 11.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.09 | -0.03 | -0.04 | -0.02 | -0.04 | -0.05 | -0.00 | -0.07 | -0.01 | -0.06 | 0.00 | -0.06 | -0.10 | -0.06 | -0.02 | 0.06 | 0.04 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | -1.95 | -14.09 | -1.95 | -14.09 | -1.75 | -3.04 |
| 2013 | 0.09 | 1.01 | -10.70 | 1.01 | -10.70 | 0.55 | -0.76 |
| 2014 | -0.09 | -0.65 | -11.42 | -0.65 | -11.42 | -0.63 | -1.90 |
| 2015 | -0.11 | 0.45 | -9.65 | 0.45 | -9.65 | -0.31 | -1.39 |
| 2016 | 0.23 | 1.65 | -7.18 | 1.65 | -7.18 | 0.52 | -0.56 |
| 2017 | 0.07 | 1.39 | -10.17 | 1.39 | -10.17 | 1.20 | 0.11 |
| 2018 | -0.12 | -0.29 | -11.68 | -0.29 | -11.68 | 0.34 | -0.64 |
| 2019 | -0.26 | -0.22 | -10.64 | -0.22 | -10.64 | 0.29 | -0.77 |
| 2020 | 0.15 | 0.99 | -4.48 | 0.99 | -4.48 | 0.19 | -0.39 |
| 2021 | -0.07 | 0.51 | -6.95 | 0.51 | -6.95 | 0.69 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: 122% of the gross P&L (12% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.28% against 0.46%).
- Against the market: long side 0.26% a year (Sharpe 0.34), short side 0.20% (Sharpe 0.29; positive = its names lagged the market); long share 57%. Raw: long 8.14%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.00 | 0.34 |
| mid | 44% | 0.20% | 0.27 | 0.34 |
| high | 56% | 0.26% | 0.42 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.045% | 9.9% | 1935 |
| RETA@2016-05-26 | RETA | 0.034% | 7.4% | 800 |
| AAOI@2013-09-26 | AAOI | 0.033% | 7.2% | 1501 |
| BLUE@2013-06-19 | BLUE | 0.031% | 6.8% | 1831 |
| GME@2004-01-02 | GME | 0.029% | 6.3% | 2211 |
| PCG@2004-01-02 | PCG | 0.029% | 6.3% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.027% | 5.9% | 2497 |
| ITCI@2014-01-31 | ITCI | -0.027% | -5.9% | 1558 |
| HTI@2004-11-01 | HALO | 0.025% | 5.4% | 2500 |
| UNT@2004-01-02 | UNT | -0.024% | -5.3% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2336% | 5.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00111 | 193.5% | -0.2144% | -4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00072 | 230.9% | 0.1659% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00082 | 168.1% | -0.1381% | -3.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00088 | 146.0% | 0.1283% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00082 | 145.0% | -0.1192% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00086 | 134.8% | 0.1153% | 2.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00113 | 99.8% | -0.1128% | -2.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00128 | -87.3% | 0.1117% | 2.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1093% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.07 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **27,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
