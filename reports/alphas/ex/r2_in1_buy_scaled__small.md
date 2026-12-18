# r2_in1_buy_scaled__small

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size LB, decayed over 40 sessions, traded in the less liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1150% / 19% / 188% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / -0.14% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.20 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | 0.20 |
| residual Sharpe after momentum and reversal | 0.17 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.37 |
| rank IC x 100 | 0.27 | 0.20 |
| IC t-stat | 1.84 | 1.34 |
| P&L t-stat, gross, unsmoothed | 0.27 | 0.59 |
| Sharpe, gross, best-net half-life | 0.04 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.17** | -0.13 | 0.02 | 0.07 |
| unsmoothed (h0) | 0.09 | 0.17 | -0.13 | 0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.15 | -0.11 | -0.09 | 0.02 | -0.00 | -0.35 | -0.07 | -0.20 | -0.09 | 0.25 | 0.29 | 0.19 | 0.27 | -0.15 | 0.23 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.09 | -1.26% | 1.21% | 9.6% |
| 2 | -0.55 | -0.05 | -1.22% | 0.86% | 6.8% |
| 5 | -0.51 | -0.07 | -1.11% | 0.70% | 5.6% |
| 10 | -0.45 | -0.06 | -0.97% | 0.58% | 4.6% |
| 20 | -0.38 | -0.03 | -0.78% | 0.48% | 3.8% |
| 40 | -0.28 | 0.04 | -0.57% | 0.40% | 3.2% |
| 60 | -0.26 | 0.04 | -0.54% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.25 | 0.26 | 0.25 | 0.26 | 0.25 | 0.24 | 0.24 | 0.24 | 0.26 | 0.26 | 0.28 | 0.28 | 0.28 | 0.29 | 0.32 | 0.32 | 0.31 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.28 | -0.44 | 0.28 | -0.44 | 0.71 | 0.35 |
| 2013 | 0.17 | 0.45 | -0.27 | 0.45 | -0.27 | 0.66 | 0.32 |
| 2014 | 0.84 | -0.98 | -1.77 | -0.98 | -1.77 | -1.58 | -1.95 |
| 2015 | -0.12 | -1.70 | -2.31 | -1.70 | -2.31 | -0.73 | -1.01 |
| 2016 | -0.71 | 0.01 | -0.55 | 0.01 | -0.55 | 1.25 | 0.94 |
| 2017 | 0.54 | -0.45 | -1.25 | -0.45 | -1.25 | 0.84 | 0.48 |
| 2018 | 0.18 | 1.04 | 0.32 | 1.04 | 0.32 | -0.50 | -0.82 |
| 2019 | 0.85 | 1.82 | 1.21 | 1.82 | 1.21 | 2.28 | 2.03 |
| 2020 | 0.31 | -0.32 | -0.85 | -0.32 | -0.85 | -1.14 | -1.40 |
| 2021 | 0.42 | 0.70 | 0.10 | 0.70 | 0.10 | -1.29 | -1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: 1150% of the gross P&L (19% of the absolute contributions); top 10 names: 188%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.69% against 0.20%).
- Against the market: long side 0.61% a year (Sharpe 0.18), short side -0.42% (Sharpe -0.16; positive = its names lagged the market); long share 325%. Raw: long 8.50%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 180% | 0.37% | 0.20 | 0.69 |
| mid | -79% | -0.16% | -0.12 | 0.31 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.124% | -60.5% | 648 |
| ASPS@2009-08-10 | ASPS | 0.118% | 58.0% | 1886 |
| AXK@2004-01-02 | AXDX | 0.118% | 57.7% | 1301 |
| WD@2010-12-15 | WD | 0.103% | 50.6% | 1615 |
| AXSM@2015-11-19 | AXSM | 0.091% | 44.6% | 467 |
| TMSTw@2014-06-19 | TMST | -0.086% | -42.4% | 1173 |
| AVEO@2010-03-12 | AVEO | -0.085% | -41.9% | 355 |
| KOD@2018-10-04 | KOD | 0.085% | 41.7% | 394 |
| ARVN@2018-09-27 | ARVN | 0.082% | 40.2% | 427 |
| ZOLT@2004-01-02 |  | 0.082% | 40.0% | 543 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00989 | -62.3% | -0.6159% | -30.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00626 | 95.1% | 0.5951% | 29.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00479 | 114.4% | -0.5475% | -26.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00668 | -81.2% | -0.5419% | -26.6% | yes |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | 0.00783 | -49.6% | -0.3884% | -19.1% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.00966 | -37.9% | -0.3663% | -18.0% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.00945 | 38.4% | 0.3634% | 17.8% |  |
| 2012-08-02 | HTI@2004-11-01 | HALO | 0.00681 | -49.8% | -0.3388% | -16.6% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.00937 | -34.4% | -0.3226% | -15.8% |  |
| 2017-08-08 | DEPO@2004-01-02 | DEPO | 0.00944 | -33.4% | -0.3154% | -15.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.03 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **13,582**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
