# r2_an34_pt_against_price__nopt

No-old-target version (every item with a parsed target direction pt_dir): pt_dir * own63 < 0 with |own63| >= 0.10, own63 = the stock's own 63-session log return through k-1; x = pt_dir * (1 + min(|own63|, 0.5) / 0.25), DECAY(x, k, 42); gated z.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.08 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -201% / 18% / -307% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.13 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / -1.09% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | -0.02 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.05 | -0.07 |
| residual Sharpe after momentum and reversal | 0.08 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.01 |
| rank IC x 100 | -0.02 | -0.04 |
| IC t-stat | -0.38 | -0.76 |
| P&L t-stat, gross, unsmoothed | 0.17 | -0.23 |
| Sharpe, gross, best-net half-life | -0.13 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.08** | -0.21 | 0.06 | 0.02 |
| unsmoothed (h0) | 0.05 | 0.08 | -0.21 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | -0.03 | 0.01 | 0.01 | -0.04 | -0.22 | 0.01 | -0.10 | -0.06 | 0.09 | 0.09 | 0.13 | 0.11 | -0.07 | 0.07 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.05 | -2.09% | 2.25% | 17.9% |
| 2 | -0.42 | -0.19 | -3.13% | 1.49% | 11.9% |
| 5 | -0.47 | -0.27 | -3.29% | 1.15% | 9.1% |
| 10 | -0.45 | -0.27 | -2.90% | 0.91% | 7.2% |
| 20 | -0.38 | -0.22 | -2.21% | 0.72% | 5.7% |
| 40 | -0.35 | -0.19 | -1.74% | 0.56% | 4.4% |
| 60 | -0.29 | -0.13 | -1.33% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.02 | -0.04 | -0.02 | -0.05 | -0.06 | -0.06 | -0.05 | -0.03 | -0.05 | -0.06 | -0.06 | -0.06 | -0.08 | -0.10 | -0.07 | -0.07 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.52 | 0.02 | 0.52 | 0.02 | 2.61 | 2.39 |
| 2013 | 0.22 | -0.28 | -0.65 | -0.28 | -0.65 | -0.47 | -0.68 |
| 2014 | -0.18 | -0.13 | -0.43 | -0.13 | -0.43 | -0.98 | -1.12 |
| 2015 | 0.01 | -0.40 | -0.77 | -0.40 | -0.77 | -1.16 | -1.32 |
| 2016 | -0.00 | 1.29 | 1.02 | 1.29 | 1.02 | -0.96 | -1.14 |
| 2017 | 0.24 | 0.18 | -0.04 | 0.18 | -0.04 | 1.78 | 1.60 |
| 2018 | -0.23 | -0.51 | -0.79 | -0.51 | -0.79 | -0.20 | -0.32 |
| 2019 | -0.15 | 0.09 | -0.35 | 0.09 | -0.35 | -1.34 | -1.53 |
| 2020 | -0.16 | -0.30 | -0.73 | -0.30 | -0.73 | -0.44 | -0.63 |
| 2021 | 0.10 | 0.39 | 0.00 | 0.39 | 0.00 | 1.60 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: -201% of the gross P&L (18% of the absolute contributions); top 10 names: -307%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.47% against 0.38%).
- Against the market: long side -1.36% a year (Sharpe -0.23), short side 1.77% (Sharpe 0.30; positive = its names lagged the market); long share -334%. Raw: long 5.79%, short -5.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.06% | 0.02 | 0.13 |
| mid | 261% | 0.99% | 0.20 | 0.26 |
| high | -177% | -0.67% | -0.13 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AERI@2013-10-25 | AERI | -0.733% | -193.5% | 162 |
| AVII@2004-01-02 | SRPT | -0.665% | -175.5% | 510 |
| KPTI@2013-11-06 | KPTI | 0.486% | 128.4% | 116 |
| ZONA@2004-01-02 | RPRX | 0.452% | 119.4% | 42 |
| PRTA@2012-12-21 | PRTA | 0.440% | 116.2% | 84 |
| AVXS@2016-02-11 | AVXS | -0.398% | -105.0% | 43 |
| CPE@2004-01-02 | CPE | -0.397% | -104.8% | 104 |
| BCRX@2004-01-02 | BCRX | -0.395% | -104.3% | 37 |
| KEYW@2010-10-01 | KEYW | 0.382% | 100.9% | 36 |
| TSLA@2010-06-29 | TSLA | -0.337% | -89.0% | 635 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.06751 | -68.8% | 4.6439% | 122.8% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.04794 | 81.6% | -3.9106% | -103.4% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.08089 | 46.6% | 3.7724% | 99.7% |  |
| 2014-08-06 | GRPN@2011-11-04 | GRPN | 0.25304 | -12.7% | -3.2180% | -85.1% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.05938 | 50.0% | -2.9711% | -78.6% |  |
| 2014-10-10 | FCS@2004-01-02 | FCS | -0.14273 | -14.9% | 2.1277% | 56.3% |  |
| 2014-01-24 | ARIA@2004-01-02 | ARIA | 0.10798 | 19.5% | 2.1107% | 55.8% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.06841 | 30.5% | 2.0888% | 55.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.02511 | -81.2% | 2.0384% | 53.9% | yes |
| 2014-10-13 | CPE@2004-01-02 | CPE | 0.12232 | -16.1% | -1.9746% | -52.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.08 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **92,087**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
