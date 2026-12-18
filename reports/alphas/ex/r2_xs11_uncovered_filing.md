# r2_xs11_uncovered_filing

Part (i): a hard (f8H) non-earnings 8-K known on t0 with no non-LIST Benzinga article in the return windows of t0-1 .. t0+1; score = the day-0 reaction z0 (FL convention, clipped +-3) decayed linearly over 15 sessions from t0+2 (catalogue).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.47 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.34 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 28% / 21% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 6.7% |
| cost-model cost a year | 2.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.30% / 0.81% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.38 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.14 | 0.05 |
| residual Sharpe after momentum and reversal | 0.47 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.38 |
| rank IC x 100 | 0.02 | 0.01 |
| IC t-stat | 0.39 | 0.31 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.13 |
| Sharpe, gross, best-net half-life | 0.29 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.16 |
| best-net half-life | 20 | 60 |
| style R² | 0.08 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.34 | **0.47** | 0.03 | -0.10 | 0.04 |
| unsmoothed (h0) | 0.14 | 0.35 | -0.04 | -0.22 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.14 | -0.05 | 0.07 | -0.01 | -0.13 | 0.12 | 0.14 | -0.00 | 0.13 | -0.05 | -0.05 | -0.04 | -0.06 | 0.02 | 0.08 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.13 | 0.14 | -3.92% | 4.14% | 32.9% |
| 2 | -0.62 | 0.33 | -1.84% | 2.55% | 20.2% |
| 5 | -0.48 | 0.34 | -1.18% | 1.78% | 14.2% |
| 10 | -0.37 | 0.34 | -0.78% | 1.25% | 9.9% |
| 20 | -0.32 | 0.29 | -0.58% | 0.84% | 6.7% |
| 40 | -0.33 | 0.20 | -0.52% | 0.59% | 4.7% |
| 60 | -0.33 | 0.16 | -0.51% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.03 | 0.03 | 0.00 | 0.04 | 0.05 | 0.10 | 0.10 | 0.07 | 0.09 | 0.05 | 0.03 | 0.03 | 0.04 | 0.06 | 0.05 | 0.08 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | -0.73 | -1.64 | -0.10 | -1.65 | -1.13 | -1.90 |
| 2013 | -0.00 | 1.11 | 0.18 | -0.55 | -2.29 | 0.88 | 0.09 |
| 2014 | -0.16 | 0.41 | -0.45 | -0.02 | -1.49 | 0.24 | -0.48 |
| 2015 | 0.10 | 1.81 | 1.10 | 0.46 | -0.90 | 1.96 | 1.34 |
| 2016 | 0.24 | 1.02 | 0.30 | 2.92 | 1.50 | 0.54 | -0.07 |
| 2017 | 0.07 | -0.38 | -1.20 | -1.12 | -2.27 | 0.14 | -0.56 |
| 2018 | 0.01 | 0.09 | -0.75 | -0.51 | -1.89 | 0.49 | -0.22 |
| 2019 | 0.13 | 0.33 | -0.42 | -0.26 | -1.67 | 0.31 | -0.33 |
| 2020 | -0.07 | 0.33 | -0.14 | 0.54 | -0.29 | 0.24 | -0.19 |
| 2021 | 0.06 | -0.54 | -1.17 | -0.12 | -1.31 | -0.67 | -1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.34

- Top 1% of name-days: -11% of the gross P&L (28% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.70% against 0.72%).
- Against the market: long side -0.45% a year (Sharpe -0.29), short side 1.16% (Sharpe 0.70; positive = its names lagged the market); long share -64%. Raw: long 7.40%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.39% | 0.27 | 0.34 |
| mid | 42% | 0.30% | 0.21 | 0.35 |
| high | 4% | 0.03% | 0.03 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.198% | -27.6% | 251 |
| NVAX@2004-01-02 | NVAX | 0.089% | 12.4% | 582 |
| ANAC@2010-11-24 |  | 0.076% | 10.6% | 568 |
| CLSK@2020-01-24 | CLSK | -0.075% | -10.4% | 214 |
| CTMX@2015-10-08 | CTMX | -0.073% | -10.1% | 761 |
| TRNE@2019-05-03 | DM | 0.071% | 9.9% | 224 |
| BCEI@2011-12-15 |  | 0.071% | 9.8% | 1480 |
| WAB@2004-01-02 | WAB | 0.067% | 9.3% | 2517 |
| CDIS@2004-01-02 | HLX | 0.064% | 8.8% | 1939 |
| LPSN@2004-01-02 | LPSN | 0.061% | 8.5% | 2241 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00670 | 87.7% | -0.5876% | -8.2% |  |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.01020 | 50.6% | -0.5160% | -7.2% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.01617 | 31.8% | -0.5148% | -7.2% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | 0.00769 | 59.0% | 0.4535% | 6.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00615 | -69.4% | 0.4267% | 5.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00240 | 172.2% | -0.4129% | -5.7% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00841 | -48.4% | -0.4076% | -5.7% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | -0.01617 | 24.8% | -0.4010% | -5.6% |  |
| 2015-01-13 | ASPS@2009-08-10 | ASPS | -0.01026 | -38.8% | 0.3981% | 5.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00133 | 295.4% | 0.3942% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 130% of the gross P&L (15% of the absolute contributions); top 10 names: -145%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.88% against 0.47%).
- Against the market: long side -0.88% a year (Sharpe -0.36), short side 1.30% (Sharpe 0.49; positive = its names lagged the market); long share -208%. Raw: long 6.98%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 0.50% | 0.21 | 0.35 |
| mid | -60% | -0.28% | -0.13 | 0.35 |
| high | 54% | 0.26% | 0.15 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.229% | -48.5% | 83 |
| ZGNX@2010-11-23 | ZGNX | -0.223% | -47.2% | 221 |
| AAVL@2014-07-31 | ADVM | -0.177% | -37.5% | 219 |
| RNT@2004-01-02 | PRG | 0.142% | 30.1% | 500 |
| CDIS@2004-01-02 | HLX | 0.142% | 30.0% | 518 |
| PENN@2004-01-02 | PENN | 0.137% | 29.0% | 397 |
| GDOT@2010-07-22 | GDOT | -0.129% | -27.2% | 444 |
| AERI@2013-10-25 | AERI | -0.120% | -25.3% | 167 |
| NABI@2004-01-02 | VXRT | -0.115% | -24.3% | 99 |
| CEMP@2012-02-03 | CEMP | -0.114% | -24.2% | 60 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01509 | 172.2% | -2.5984% | -55.0% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01744 | -57.8% | -1.0076% | -21.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01020 | 87.7% | -0.8947% | -18.9% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.01403 | -63.6% | -0.8927% | -18.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00901 | -81.2% | -0.7312% | -15.5% | yes |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.01008 | -62.3% | -0.6282% | -13.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00865 | -69.4% | 0.6003% | 12.7% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.00999 | 58.4% | -0.5835% | -12.3% |  |
| 2019-08-09 | PUMP@2017-03-17 | PUMP | 0.02157 | -26.5% | -0.5710% | -12.1% |  |
| 2021-11-02 | CHGG@2013-11-13 | CHGG | -0.01169 | -48.8% | 0.5706% | 12.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.04 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **15,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
