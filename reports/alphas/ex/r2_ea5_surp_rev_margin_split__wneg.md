# r2_ea5_surp_rev_margin_split__wneg

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(rev) - 0.5 z(margin) (weights 1, -0.5), linear decay over 42 sessions.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | -0.11 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.05 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 242% / 18% / 2128% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | -0.08 | -0.07 |
| residual Sharpe after momentum and reversal | -0.11 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.05 |
| rank IC x 100 | 0.06 | 0.07 |
| IC t-stat | 1.17 | 1.23 |
| P&L t-stat, gross, unsmoothed | -0.26 | -0.21 |
| Sharpe, gross, best-net half-life | 0.01 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.02 | **-0.11** | 0.08 | 0.01 | 0.07 |
| unsmoothed (h0) | -0.08 | -0.21 | 0.08 | 0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.04 | 0.15 | 0.01 | -0.06 | 0.02 | 0.33 | -0.06 | 0.27 | 0.04 | -0.18 | -0.20 | -0.18 | -0.22 | 0.30 | 0.21 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | -0.08 | -2.28% | 1.92% | 15.2% |
| 2 | -1.12 | 0.02 | -1.47% | 1.25% | 9.9% |
| 5 | -0.95 | -0.05 | -1.15% | 0.85% | 6.8% |
| 10 | -0.75 | -0.05 | -0.90% | 0.60% | 4.8% |
| 20 | -0.60 | -0.04 | -0.74% | 0.46% | 3.6% |
| 40 | -0.48 | 0.00 | -0.61% | 0.37% | 3.0% |
| 60 | -0.43 | 0.01 | -0.56% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.10 | 0.09 | 0.10 | 0.13 | 0.10 | 0.11 | 0.13 | 0.10 | 0.08 | 0.08 | 0.09 | 0.08 | 0.10 | 0.09 | 0.10 | 0.10 | 0.13 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.19 | 0.73 | 0.24 | 0.88 | 0.11 | 0.43 | 0.17 |
| 2013 | -0.02 | -0.43 | -2.00 | -0.58 | -2.61 | -0.39 | -1.05 |
| 2014 | 0.25 | 1.23 | -0.38 | 0.75 | -1.31 | -0.06 | -0.75 |
| 2015 | -0.02 | -0.46 | -1.94 | -1.16 | -3.06 | 1.08 | 0.48 |
| 2016 | -0.24 | -2.23 | -3.65 | -2.67 | -4.52 | -2.10 | -2.62 |
| 2017 | -0.08 | -1.63 | -3.28 | -2.05 | -4.08 | 1.07 | 0.41 |
| 2018 | 0.06 | 0.23 | -1.16 | -0.12 | -1.89 | 0.65 | 0.09 |
| 2019 | 0.57 | 1.38 | 0.18 | 1.45 | -0.05 | -0.60 | -1.10 |
| 2020 | 0.11 | -0.06 | -0.94 | 0.62 | -0.50 | -0.09 | -0.45 |
| 2021 | 0.05 | 0.37 | -0.74 | 0.30 | -1.20 | 0.18 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.02

- Top 1% of name-days: 242% of the gross P&L (18% of the absolute contributions); top 10 names: 2128%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.07% against 0.02%).
- Against the market: long side 0.47% a year (Sharpe 0.29), short side -0.45% (Sharpe -0.27; positive = its names lagged the market); long share 3034%. Raw: long 8.12%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1885% | 0.39% | 0.43 | 0.31 |
| mid | -603% | -0.12% | -0.13 | 0.32 |
| high | -1182% | -0.24% | -0.32 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TITN@2007-12-06 | TITN | 0.121% | 584.5% | 1042 |
| CYBX@2004-01-02 | LIVN | 0.118% | 567.7% | 2407 |
| LNN@2004-01-02 | LNN | 0.059% | 286.1% | 2394 |
| GMS@2016-05-26 | GMS | 0.053% | 257.0% | 1088 |
| FNSR@2004-01-02 |  | -0.050% | -240.8% | 1837 |
| VRA@2010-10-21 | VRA | 0.049% | 238.0% | 1907 |
| AVAV@2007-01-23 | AVAV | 0.046% | 223.9% | 2394 |
| WOR@2004-01-02 | WOR | 0.046% | 220.7% | 2393 |
| ATU@2004-01-02 | EPAC | -0.044% | -210.6% | 2358 |
| MRVL@2004-01-02 | MRVL | 0.042% | 201.3% | 2358 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.10240 | -6.4% | -0.6539% | -316.2% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.08721 | 7.3% | 0.6378% | 308.4% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.11189 | 5.6% | 0.6237% | 301.6% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.10400 | -5.0% | 0.5244% | 253.6% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.09834 | 5.0% | 0.4919% | 237.9% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.10102 | 4.8% | 0.4897% | 236.8% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.09553 | 4.6% | -0.4371% | -211.4% |  |
| 2012-06-13 | TITN@2007-12-06 | TITN | 0.11120 | -3.5% | -0.3880% | -187.6% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.11058 | -3.5% | -0.3869% | -187.1% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.09172 | -4.2% | 0.3856% | 186.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -224% of the gross P&L (15% of the absolute contributions); top 10 names: -385%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.08% against -0.12%).
- Against the market: long side 0.47% a year (Sharpe 0.28), short side -0.60% (Sharpe -0.34; positive = its names lagged the market); long share -388%. Raw: long 8.13%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -223% | 0.26% | 0.27 | 0.31 |
| mid | 180% | -0.21% | -0.20 | 0.32 |
| high | 144% | -0.17% | -0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.093% | -79.4% | 1466 |
| TITN@2007-12-06 | TITN | 0.091% | -77.7% | 373 |
| LNN@2004-01-02 | LNN | 0.079% | -67.0% | 1554 |
| AVAV@2007-01-23 | AVAV | 0.065% | -55.3% | 896 |
| CMN@2004-01-02 |  | 0.062% | -52.5% | 1403 |
| WOR@2004-01-02 | WOR | 0.062% | -52.3% | 1470 |
| ATU@2004-01-02 | EPAC | -0.059% | 49.9% | 1262 |
| GMS@2016-05-26 | GMS | 0.059% | -49.7% | 734 |
| VRA@2010-10-21 | VRA | 0.053% | -45.1% | 998 |
| SVU@2004-01-02 | SVU | -0.052% | 43.7% | 631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.10629 | -6.4% | -0.6787% | 57.7% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.07543 | 7.3% | 0.5516% | -46.9% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.10245 | -5.0% | 0.5166% | -43.9% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.08942 | 5.6% | 0.4984% | -42.4% |  |
| 2012-06-19 | TITN@2007-12-06 | TITN | 0.09498 | 4.8% | 0.4605% | -39.1% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.09901 | 4.6% | -0.4530% | 38.5% |  |
| 2012-06-13 | TITN@2007-12-06 | TITN | 0.12766 | -3.5% | -0.4454% | 37.9% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.08547 | 5.0% | 0.4275% | -36.3% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.05764 | -6.9% | 0.3972% | -33.8% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | 0.02781 | -13.8% | -0.3826% | 32.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **38,964**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
