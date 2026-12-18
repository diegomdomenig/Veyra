# r2_xs23_ea_surprise_x_cgo__xlt_absint_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; linear pure interaction with the clean CGO (as __xlt_absint) on own-scale SURP; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 15% / 4% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.50 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.37 | 0.38 |
| residual Sharpe after momentum and reversal | 0.47 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.49 |
| rank IC x 100 | 0.03 | 0.00 |
| IC t-stat | 0.61 | 0.02 |
| P&L t-stat, gross, unsmoothed | 1.19 | 1.28 |
| Sharpe, gross, best-net half-life | 0.48 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.47** | 0.02 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.37 | 0.43 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.08 | -0.08 | 0.03 | -0.05 | 0.08 | -0.02 | 0.06 | -0.02 | 0.03 | -0.04 | -0.03 | -0.04 | 0.07 | 0.03 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | 0.37 | -1.24% | 1.49% | 11.8% |
| 2 | -0.63 | 0.36 | -0.73% | 0.93% | 7.3% |
| 5 | -0.41 | 0.37 | -0.46% | 0.67% | 5.3% |
| 10 | -0.24 | 0.42 | -0.27% | 0.53% | 4.2% |
| 20 | -0.13 | 0.45 | -0.15% | 0.45% | 3.6% |
| 40 | -0.07 | 0.47 | -0.07% | 0.39% | 3.1% |
| 60 | -0.04 | 0.48 | -0.05% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.01 | 0.01 | 0.02 | -0.01 | 0.00 | 0.02 | 0.01 | -0.02 | -0.01 | -0.03 | -0.02 | -0.03 | -0.03 | -0.05 | -0.01 | -0.01 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.15 | 2.97 | 2.64 | 2.14 | 1.29 | 2.97 | 2.64 |
| 2014 | -0.03 | -0.29 | -0.97 | -0.35 | -2.20 | -0.29 | -0.97 |
| 2015 | -0.12 | -0.42 | -1.10 | 0.28 | -1.49 | -0.42 | -1.10 |
| 2016 | -0.19 | -0.03 | -0.62 | -0.87 | -2.51 | -0.03 | -0.62 |
| 2017 | 0.01 | 0.18 | -0.52 | 1.52 | -0.26 | 0.18 | -0.52 |
| 2018 | -0.05 | 0.74 | 0.09 | 0.33 | -1.46 | 0.74 | 0.09 |
| 2019 | 0.03 | -0.90 | -1.49 | 0.30 | -1.24 | -0.90 | -1.49 |
| 2020 | 0.13 | -0.50 | -0.99 | -0.24 | -1.29 | -0.50 | -0.99 |
| 2021 | 0.39 | 1.64 | 1.15 | 0.33 | -1.15 | 1.64 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: 74% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.54% against 0.54%).
- Against the market: long side 0.71% a year (Sharpe 0.64), short side -0.17% (Sharpe -0.15; positive = its names lagged the market); long share 130%. Raw: long 6.93%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.45% | 0.58 | 0.26 |
| mid | -6% | -0.03% | -0.04 | 0.28 |
| high | 21% | 0.11% | 0.16 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.081% | 15.1% | 1276 |
| ADSK@2004-01-02 | ADSK | 0.076% | 14.2% | 2158 |
| FNSR@2004-01-02 |  | -0.073% | -13.7% | 1581 |
| TIBX@2004-01-02 |  | 0.072% | 13.5% | 386 |
| NVAX@2004-01-02 | NVAX | -0.062% | -11.6% | 912 |
| FIVN@2014-04-04 | FIVN | -0.062% | -11.5% | 1174 |
| SHOP@2015-05-21 | SHOP | -0.052% | -9.7% | 862 |
| TTWO@2004-01-02 | TTWO | -0.049% | -9.2% | 2158 |
| CONN@2004-01-02 | CONN | 0.047% | 8.7% | 1702 |
| RRC@2004-01-02 | RRC | 0.045% | 8.4% | 1892 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.06055 | -8.6% | -0.5187% | -9.7% |  |
| 2013-06-13 | ADSK@2004-01-02 | ADSK | -0.14141 | 2.7% | -0.3846% | -7.2% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.06674 | 5.7% | 0.3800% | 7.1% |  |
| 2013-06-11 | ALOG@2004-01-02 | ALOG | -0.19528 | -1.8% | 0.3488% | 6.5% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.09430 | -3.5% | -0.3264% | -6.1% |  |
| 2013-06-11 | ADSK@2004-01-02 | ADSK | -0.17163 | -1.8% | 0.3054% | 5.7% |  |
| 2013-07-11 | CIEN@2004-01-02 | CIEN | 0.02971 | 10.2% | 0.3027% | 5.7% |  |
| 2013-07-17 | AVAV@2007-01-23 | AVAV | 0.02114 | 14.1% | 0.2990% | 5.6% |  |
| 2013-06-14 | ADSK@2004-01-02 | ADSK | -0.13458 | -2.2% | 0.2963% | 5.5% |  |
| 2013-06-10 | ADSK@2004-01-02 | ADSK | -0.15657 | -1.9% | 0.2905% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 88% of the gross P&L (16% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.55% against 0.46%).
- Against the market: long side 0.74% a year (Sharpe 0.55), short side -0.28% (Sharpe -0.21; positive = its names lagged the market); long share 161%. Raw: long 6.97%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.30% | 0.35 | 0.26 |
| mid | 15% | 0.07% | 0.08 | 0.28 |
| high | 20% | 0.09% | 0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALOG@2004-01-02 |  | 0.087% | 18.7% | 1038 |
| FNSR@2004-01-02 |  | -0.070% | -15.0% | 1293 |
| TTWO@2004-01-02 | TTWO | -0.062% | -13.3% | 1704 |
| CONN@2004-01-02 | CONN | 0.060% | 13.0% | 1323 |
| ADSK@2004-01-02 | ADSK | 0.058% | 12.5% | 1745 |
| TIBX@2004-01-02 | TIBX | 0.054% | 11.7% | 255 |
| FDS@2004-01-02 | FDS | -0.052% | -11.2% | 1690 |
| UAUA@2006-02-02 | UAL | 0.052% | 11.2% | 1733 |
| NVAX@2004-01-02 | NVAX | -0.044% | -9.4% | 724 |
| BOBE@2004-01-02 |  | 0.042% | 9.0% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-12 | TTWO@2004-01-02 | TTWO | 0.04680 | -8.6% | -0.4009% | -8.7% |  |
| 2013-06-13 | ADSK@2004-01-02 | ADSK | -0.12830 | 2.7% | -0.3489% | -7.5% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | -0.00627 | 52.1% | -0.3267% | -7.1% |  |
| 2013-06-10 | ADSK@2004-01-02 | ADSK | -0.17586 | -1.9% | 0.3263% | 7.0% |  |
| 2013-06-25 | MW@2004-01-02 | MW | 0.05563 | 5.7% | 0.3167% | 6.8% |  |
| 2013-06-11 | ALOG@2004-01-02 | ALOG | -0.17542 | -1.8% | 0.3134% | 6.8% |  |
| 2013-06-11 | ADSK@2004-01-02 | ADSK | -0.17205 | -1.8% | 0.3061% | 6.6% |  |
| 2013-06-24 | TIBX@2004-01-02 | TIBX | 0.07750 | -3.7% | -0.2874% | -6.2% |  |
| 2013-06-14 | PEGA@2004-01-02 | PEGA | 0.08207 | -3.5% | -0.2840% | -6.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00231 | 120.1% | -0.2775% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.05 | -0.00 |

## Trials

Trials in this window, every evaluation counted: **60,398**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
