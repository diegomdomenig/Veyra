# r2_fs29_cover_vs_bs_gap__cont_h63

__dec_cont held 63 sessions.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.90 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.74 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 257% / 25% / 69% |
| rank IC (1 session ahead), mean | -0.0073 |
| IC information ratio, annualised | -1.34 |
| IC t-stat (Newey-West, 10 lags) | -4.51 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | 0.0028 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.95% / -0.44% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.54 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.68 | 0.49 |
| residual Sharpe after momentum and reversal | 0.90 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.60 |
| rank IC x 100 | -0.73 | -0.35 |
| IC t-stat | -4.51 | -2.75 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.57 |
| Sharpe, gross, best-net half-life | 0.70 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.30 |
| best-net half-life | 10 | 10 |
| style R² | 0.20 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.74 | **0.90** | -0.15 | -0.00 | 0.09 |
| unsmoothed (h0) | 0.68 | 0.84 | -0.15 | -0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.04 | -0.18 | 0.05 | -0.05 | 0.03 | -0.30 | 0.03 | -0.26 | 0.07 | 0.21 | 0.27 | 0.28 | 0.25 | -0.19 | 0.20 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.15 | 0.68 | 0.36% | 0.99% | 7.9% |
| 2 | 0.32 | 0.74 | 0.72% | 0.72% | 5.8% |
| 5 | 0.28 | 0.65 | 0.63% | 0.58% | 4.6% |
| 10 | 0.39 | 0.70 | 0.86% | 0.43% | 3.4% |
| 20 | 0.22 | 0.51 | 0.45% | 0.38% | 3.0% |
| 40 | 0.10 | 0.39 | 0.20% | 0.33% | 2.6% |
| 60 | 0.03 | 0.32 | 0.06% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.73 | -0.72 | -0.70 | -0.71 | -0.70 | -0.69 | -0.69 | -0.65 | -0.70 | -0.66 | -0.71 | -0.70 | -0.72 | -0.74 | -0.74 | -0.70 | -0.69 | -0.68 | -0.65 | -0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.14 | 0.15 | -0.29 | -0.21 | -0.72 | 0.31 | -0.02 |
| 2013 | -0.86 | 1.69 | 1.18 | 1.20 | 0.55 | 1.10 | 0.72 |
| 2014 | -1.08 | 0.22 | -0.33 | 0.60 | -0.08 | 0.04 | -0.36 |
| 2015 | -1.23 | 0.74 | 0.36 | 0.57 | 0.10 | 0.82 | 0.55 |
| 2016 | -0.42 | 2.10 | 1.67 | 2.06 | 1.52 | 2.33 | 2.02 |
| 2017 | -0.85 | 0.63 | 0.08 | 0.59 | -0.12 | 0.85 | 0.49 |
| 2018 | -0.61 | -0.68 | -1.17 | -1.01 | -1.65 | -0.45 | -0.81 |
| 2019 | -0.54 | 0.27 | -0.12 | 0.37 | -0.11 | 0.04 | -0.23 |
| 2020 | 0.84 | 0.55 | 0.21 | 0.80 | 0.37 | 0.41 | 0.15 |
| 2021 | -1.39 | 1.76 | 1.37 | 1.71 | 1.21 | 1.51 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.74

- Top 1% of name-days: 257% of the gross P&L (25% of the absolute contributions); top 10 names: 69%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.68% against 1.70%).
- Against the market: long side 2.02% a year (Sharpe 0.74), short side -0.34% (Sharpe -0.20; positive = its names lagged the market); long share 120%. Raw: long 9.90%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.31% | 0.22 | 0.28 |
| mid | 33% | 0.56% | 0.34 | 0.33 |
| high | 48% | 0.82% | 0.54 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGO@2004-04-23 | AGO | 0.239% | 14.1% | 2441 |
| EDMC@2009-10-02 | EDMC | -0.162% | -9.5% | 147 |
| DVA@2004-01-02 | DVA | 0.148% | 8.7% | 2437 |
| HMST@2012-02-10 | HMST | 0.145% | 8.6% | 1180 |
| GMCR@2004-01-02 |  | 0.141% | 8.3% | 1032 |
| WRLD@2004-01-02 | WRLD | 0.141% | 8.3% | 2073 |
| LOW@2004-01-02 | LOW | 0.133% | 7.8% | 2388 |
| LRCX@2004-01-02 | LRCX | 0.133% | 7.8% | 2414 |
| MYGN@2004-01-02 | MYGN | 0.132% | 7.8% | 2420 |
| URI@2004-01-02 | URI | 0.127% | 7.5% | 2456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.06215 | 16.4% | 1.0198% | 6.0% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.06479 | 12.4% | 0.8034% | 4.7% |  |
| 2020-10-29 | FCN@2004-01-02 | FCN | 0.04533 | -11.8% | -0.5334% | -3.1% |  |
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.02511 | 20.4% | 0.5126% | 3.0% |  |
| 2020-10-05 | AGO@2004-04-23 | AGO | 0.06204 | 8.1% | 0.5052% | 3.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00637 | 71.9% | 0.4584% | 2.7% |  |
| 2020-11-09 | AGO@2004-04-23 | AGO | 0.02921 | 14.9% | 0.4358% | 2.6% |  |
| 2020-09-21 | HMST@2012-02-10 | HMST | 0.06511 | -6.3% | -0.4093% | -2.4% |  |
| 2020-10-27 | AGO@2004-04-23 | AGO | 0.04715 | -8.6% | -0.4066% | -2.4% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.00803 | -44.6% | -0.3586% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 264% of the gross P&L (25% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.57% against 1.60%).
- Against the market: long side 1.97% a year (Sharpe 0.72), short side -0.39% (Sharpe -0.23; positive = its names lagged the market); long share 125%. Raw: long 9.85%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.14% | 0.10 | 0.28 |
| mid | 42% | 0.68% | 0.39 | 0.33 |
| high | 49% | 0.78% | 0.50 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | -0.187% | -11.7% | 144 |
| LOW@2004-01-02 | LOW | 0.156% | 9.8% | 2333 |
| AGO@2004-04-23 | AGO | 0.155% | 9.7% | 2383 |
| DVA@2004-01-02 | DVA | 0.144% | 9.0% | 2368 |
| WRLD@2004-01-02 | WRLD | 0.141% | 8.9% | 2013 |
| HMST@2012-02-10 | HMST | 0.139% | 8.7% | 1156 |
| GMCR@2004-01-02 |  | 0.137% | 8.6% | 1016 |
| ORLY@2004-01-02 | ORLY | 0.131% | 8.2% | 2378 |
| MYGN@2004-01-02 | MYGN | 0.130% | 8.1% | 2370 |
| JBL@2004-01-02 | JBL | 0.129% | 8.1% | 2247 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.06218 | 16.4% | 1.0202% | 6.4% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.06481 | 12.4% | 0.8036% | 5.0% |  |
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.02679 | 20.4% | 0.5468% | 3.4% |  |
| 2020-10-29 | FCN@2004-01-02 | FCN | 0.04300 | -11.8% | -0.5061% | -3.2% |  |
| 2020-10-05 | AGO@2004-04-23 | AGO | 0.06210 | 8.1% | 0.5057% | 3.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00637 | 71.9% | 0.4582% | 2.9% |  |
| 2012-02-16 | CRMT@2004-01-02 | CRMT | 0.03203 | 13.2% | 0.4215% | 2.6% |  |
| 2020-08-31 | RGS@2004-01-02 | RGS | -0.02241 | -18.6% | 0.4171% | 2.6% |  |
| 2020-09-21 | HMST@2012-02-10 | HMST | 0.06510 | -6.3% | -0.4093% | -2.6% |  |
| 2014-02-06 | GMCR@2004-01-02 | GMCR | 0.01550 | 26.2% | 0.4066% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | -0.71 | -0.67 |

## Trials

Trials in this window, every evaluation counted: **12,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
