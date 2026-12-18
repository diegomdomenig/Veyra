# r2_fl31_voluntary_disclosure_abnormal__sil_all

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last non-earnings, non-M&A 8-K (any item other than 9.01) / its median gap between non-earnings, non-M&A 8-K (any item other than 9.01)s over the 480 sessions to that filing, 5), for firms with 6+ non-earnings, non-M&A 8-K (any item other than 9.01)s on rows t-504 .. t-1 (is it voluntary items or any filing?).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.00** |
| Sharpe, gross, unsmoothed | -0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.14 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.04 / -0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35234% / 13% / -267% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.75 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.00 | -0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.53 | -0.60 |
| residual Sharpe after momentum and reversal | 0.14 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | -0.13 |
| rank IC x 100 | -0.03 | -0.06 |
| IC t-stat | -0.75 | -1.40 |
| P&L t-stat, gross, unsmoothed | -1.83 | -2.05 |
| Sharpe, gross, best-net half-life | -0.00 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.67 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.00 | **0.14** | 0.00 | -0.05 | 0.03 |
| unsmoothed (h0) | -0.53 | -0.44 | 0.00 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.06 | -0.07 | 0.09 | -0.22 | 0.01 | 0.17 | -0.02 | 0.04 | 0.05 | -0.09 | -0.02 | -0.13 | -0.09 | 0.11 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.45 | -0.53 | -2.55% | 1.74% | 13.8% |
| 2 | -1.95 | -0.58 | -2.02% | 1.17% | 9.3% |
| 5 | -1.70 | -0.57 | -1.77% | 0.93% | 7.4% |
| 10 | -1.44 | -0.49 | -1.52% | 0.75% | 5.9% |
| 20 | -1.15 | -0.38 | -1.24% | 0.58% | 4.6% |
| 40 | -0.81 | -0.17 | -0.89% | 0.45% | 3.6% |
| 60 | -0.57 | -0.00 | -0.64% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.03 | -0.01 | 0.02 | -0.00 | 0.00 | -0.01 | -0.00 | -0.00 | 0.01 | 0.02 | 0.01 | 0.02 | -0.00 | 0.01 | -0.00 | 0.00 | 0.01 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -1.29 | -1.90 | -0.55 | -2.92 | -1.29 | -1.90 |
| 2013 | -0.08 | -0.11 | -0.79 | -0.37 | -2.88 | -0.11 | -0.79 |
| 2014 | -0.08 | 0.35 | -0.29 | -1.62 | -3.97 | 0.35 | -0.29 |
| 2015 | 0.07 | 0.68 | 0.08 | -0.18 | -2.24 | 0.68 | 0.08 |
| 2016 | 0.17 | 0.08 | -0.53 | 0.68 | -1.28 | 0.08 | -0.53 |
| 2017 | -0.15 | -0.94 | -1.63 | -1.32 | -3.49 | -0.94 | -1.63 |
| 2018 | -0.07 | 0.81 | 0.23 | -1.41 | -3.43 | 0.81 | 0.23 |
| 2019 | -0.21 | -0.96 | -1.63 | -1.50 | -3.48 | -0.96 | -1.63 |
| 2020 | -0.00 | 0.09 | -0.32 | -0.29 | -1.53 | 0.09 | -0.32 |
| 2021 | 0.14 | 0.80 | 0.25 | 0.46 | -1.27 | 0.80 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.00

- Top 1% of name-days: 35234% of the gross P&L (13% of the absolute contributions); top 10 names: -267%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.04% against -0.00%).
- Against the market: long side 0.11% a year (Sharpe 0.16), short side -0.11% (Sharpe -0.15; positive = its names lagged the market); long share 3244%. Raw: long 7.97%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24093% | 0.25% | 0.34 | 0.33 |
| mid | 11989% | -0.13% | -0.18 | 0.33 |
| high | 12204% | -0.13% | -0.20 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETS@2004-01-23 | PETS | -0.039% | 3714.8% | 2517 |
| STRP@2013-08-01 |  | 0.036% | -3452.5% | 565 |
| MPWR@2004-11-19 | MPWR | 0.035% | -3305.9% | 2517 |
| OIS@2004-01-02 | OIS | 0.034% | -3283.1% | 2075 |
| NVAX@2004-01-02 | NVAX | 0.033% | -3192.9% | 985 |
| IMMU@2004-01-02 |  | -0.033% | 3178.6% | 926 |
| COI@2004-01-02 | CCOI | -0.033% | 3154.1% | 2517 |
| CDNA@2014-07-17 | CDNA | -0.031% | 2916.7% | 819 |
| WMS@2014-07-25 | WMS | -0.030% | 2827.8% | 1365 |
| POOL@2004-01-02 | POOL | 0.030% | -2824.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00237 | 199.7% | 0.4742% | -4527.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00156 | 171.6% | -0.2674% | 2553.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00070 | 295.4% | 0.2081% | -1986.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 230.9% | 0.2025% | -1933.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00224 | 87.3% | -0.1952% | 1864.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00129 | 145.0% | -0.1870% | 1785.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00199 | 92.5% | -0.1836% | 1752.9% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00208 | 85.3% | -0.1777% | 1697.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00149 | 108.0% | 0.1610% | -1536.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00092 | 151.2% | 0.1386% | -1323.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.53

- Top 1% of name-days: 76% of the gross P&L (11% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe -0.48 (return a year -0.48% against -0.56%).
- Against the market: long side -0.20% a year (Sharpe -0.29), short side -0.35% (Sharpe -0.51; positive = its names lagged the market); long share 36%. Raw: long 7.66%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | -0.07% | -0.10 | 0.32 |
| mid | 82% | -0.46% | -0.66 | 0.33 |
| high | 5% | -0.03% | -0.05 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.040% | -7.2% | 1561 |
| STMP@2004-01-02 |  | 0.033% | -5.9% | 2310 |
| RH@2012-11-02 | RH | -0.032% | 5.8% | 1774 |
| AAOI@2013-09-26 | AAOI | -0.030% | 5.3% | 1525 |
| ERI@2014-09-22 | CZR | -0.029% | 5.2% | 1177 |
| KPTI@2013-11-06 | KPTI | -0.028% | 5.0% | 1454 |
| NFLX@2004-01-02 | NFLX | 0.028% | -5.0% | 2517 |
| CDNA@2014-07-17 | CDNA | -0.027% | 4.9% | 819 |
| NLNK@2011-11-11 | NLNK | -0.027% | 4.9% | 1049 |
| ITCI@2014-01-31 | ITCI | -0.027% | 4.8% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 230.9% | 0.2670% | -4.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00108 | 199.7% | 0.2154% | -3.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00091 | 193.5% | -0.1770% | 3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1747% | 3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1611% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1517% | 2.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00106 | 124.5% | -0.1314% | 2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00090 | 145.0% | -0.1305% | 2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1293% | -2.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1205% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | -0.04 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **32,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
