# r2_xs19_ea_drift_short_response__agree

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; releases with conf > 0 only (shorts acted with the surprise), S decayed over 30 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.39 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -177% / 18% / 13% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.53 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.15 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.26 | -0.41 |
| residual Sharpe after momentum and reversal | -0.05 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.23 |
| rank IC x 100 | 0.15 | 0.13 |
| IC t-stat | 2.53 | 2.00 |
| P&L t-stat, gross, unsmoothed | -0.83 | -1.31 |
| Sharpe, gross, best-net half-life | 0.29 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **-0.05** | 0.49 | 0.04 | 0.58 |
| unsmoothed (h0) | -0.26 | -0.58 | 0.47 | 0.03 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.19 | 0.14 | 0.03 | -0.03 | 0.05 | 0.67 | -0.07 | 0.41 | 0.15 | -0.39 | -0.39 | -0.20 | -0.26 | 0.50 | 0.67 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.26 | -4.30% | 3.01% | 23.9% |
| 2 | -0.65 | -0.08 | -2.40% | 1.86% | 14.8% |
| 5 | -0.39 | 0.06 | -1.28% | 1.22% | 9.7% |
| 10 | -0.22 | 0.11 | -0.71% | 0.81% | 6.4% |
| 20 | -0.11 | 0.16 | -0.32% | 0.57% | 4.5% |
| 40 | 0.02 | 0.25 | 0.07% | 0.43% | 3.5% |
| 60 | 0.08 | 0.29 | 0.22% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.17 | 0.17 | 0.19 | 0.20 | 0.20 | 0.21 | 0.20 | 0.21 | 0.23 | 0.21 | 0.20 | 0.21 | 0.21 | 0.22 | 0.22 | 0.19 | 0.18 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.40 | 0.10 | -0.80 | -1.86 | 0.40 | 0.10 |
| 2013 | -0.03 | -0.88 | -1.28 | -1.78 | -2.93 | -0.88 | -1.28 |
| 2014 | 0.21 | 0.53 | 0.13 | 0.11 | -1.12 | 0.53 | 0.13 |
| 2015 | 0.36 | 1.23 | 0.98 | -0.16 | -1.04 | 1.23 | 0.98 |
| 2016 | 0.16 | -1.27 | -1.49 | -1.00 | -2.02 | -1.27 | -1.49 |
| 2017 | 0.35 | 0.58 | 0.31 | 0.33 | -0.46 | 0.58 | 0.31 |
| 2018 | 0.17 | 0.82 | 0.53 | 0.63 | -0.50 | 0.82 | 0.53 |
| 2019 | 0.28 | -0.30 | -0.53 | -0.37 | -1.23 | -0.30 | -0.53 |
| 2020 | -0.04 | 0.65 | 0.52 | -0.37 | -0.85 | 0.65 | 0.52 |
| 2021 | 0.24 | 0.82 | 0.62 | 0.33 | -0.39 | 0.82 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: -177% of the gross P&L (18% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.10% against 0.86%).
- Against the market: long side 1.16% a year (Sharpe 0.59), short side -0.31% (Sharpe -0.20; positive = its names lagged the market); long share 136%. Raw: long 9.02%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.30 |
| mid | 41% | 0.35% | 0.25 | 0.34 |
| high | 57% | 0.49% | 0.31 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.076% | -8.8% | 431 |
| Z@2011-07-20 | Z | 0.073% | 8.5% | 2301 |
| DXCM@2005-04-14 | DXCM | 0.066% | 7.7% | 2363 |
| TRUP@2014-07-18 | TRUP | 0.064% | 7.4% | 921 |
| SGMS@2004-01-02 | SGMS | -0.062% | -7.3% | 2517 |
| W@2014-10-02 | W | -0.060% | -7.0% | 1292 |
| TWST@2018-10-31 | TWST | 0.057% | 6.6% | 413 |
| SWKS@2004-01-02 | SWKS | 0.054% | 6.3% | 2517 |
| KNDI@2008-03-18 | KNDI | -0.052% | -6.1% | 784 |
| CLVS@2011-11-16 | CLVS | 0.050% | 5.8% | 1888 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00291 | 151.2% | -0.4402% | -5.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00135 | 295.4% | -0.3993% | -4.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00352 | 108.0% | -0.3803% | -4.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00510 | 68.6% | -0.3499% | -4.1% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00499 | 59.9% | -0.2988% | -3.5% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00871 | -32.6% | 0.2843% | 3.3% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.01010 | 28.0% | -0.2829% | -3.3% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00398 | -69.6% | 0.2767% | 3.2% |  |
| 2012-07-27 | GDOT@2010-07-22 | GDOT | 0.00441 | -61.1% | -0.2694% | -3.1% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00925 | 28.1% | -0.2597% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 208% of the gross P&L (22% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.82% against -1.04%).
- Against the market: long side 0.06% a year (Sharpe 0.02), short side -1.14% (Sharpe -0.38; positive = its names lagged the market); long share -5%. Raw: long 7.94%, short -8.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | 0.04% | 0.02 | 0.30 |
| mid | 82% | -0.85% | -0.39 | 0.33 |
| high | 22% | -0.23% | -0.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.292% | 28.1% | 116 |
| RECN@2004-01-02 | RGP | -0.225% | 21.7% | 750 |
| KBH@2004-01-02 | KBH | -0.194% | 18.7% | 570 |
| BBBY@2004-01-02 | BBBY | -0.194% | 18.7% | 427 |
| CVM@2004-01-02 | CVM | 0.174% | -16.7% | 93 |
| ZS@2018-03-16 | ZS | -0.138% | 13.3% | 180 |
| MRVL@2004-01-02 | MRVL | 0.137% | -13.2% | 632 |
| TIBX@2004-01-02 | TIBX | -0.136% | 13.1% | 240 |
| ULTA@2007-10-25 | ULTA | 0.128% | -12.3% | 595 |
| SAFM@2004-01-02 | SAFM | -0.126% | 12.1% | 723 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.01492 | 151.2% | -2.2556% | 21.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00624 | 168.1% | 1.0495% | -10.1% |  |
| 2012-07-18 | TIBX@2004-01-02 | TIBX | 0.11983 | 8.4% | 1.0020% | -9.7% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.06570 | 14.1% | -0.9237% | 8.9% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.04530 | 20.1% | 0.9084% | -8.8% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.04243 | 21.2% | -0.9003% | 8.7% |  |
| 2019-10-17 | SFIX@2017-11-17 | SFIX | 0.11425 | 7.3% | 0.8326% | -8.0% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.06339 | 12.2% | 0.7760% | -7.5% |  |
| 2012-07-24 | URI@2004-01-02 | URI | 0.08656 | -8.9% | -0.7666% | 7.4% |  |
| 2020-10-02 | NEOG@2004-01-02 | NEOG | 0.06518 | -11.5% | -0.7486% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.21 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **34,022**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
