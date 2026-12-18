# r2_in2_buy_vs_pay__large

IN2: discretionary open-market purchases (as IN1: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people, owner-days of at least $10,000) measured against the buyer's own equity pay: r = value / max(PAY, $50,000), PAY = grants of stock, units and options (at 0.35) in the 400 days before (else the same-tier roster median); x = ln(1 + r) capped at ln 6, decayed over 60 sessions, traded in the more liquid half only (catalogue: adds most in ranks 1-1,000).

Family IN, catalogue idea IN2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.19 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 297% / 17% / 155% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.19 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 4.6% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.18% / 0.30% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | 0.44 |
| residual Sharpe after momentum and reversal | 0.22 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.44 |
| rank IC x 100 | -0.16 | -0.20 |
| IC t-stat | -1.19 | -1.31 |
| P&L t-stat, gross, unsmoothed | 0.50 | 1.38 |
| Sharpe, gross, best-net half-life | 0.07 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | 0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.27 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.22** | -0.16 | 0.07 | 0.16 |
| unsmoothed (h0) | 0.17 | 0.22 | -0.16 | 0.07 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.17 | -0.11 | -0.11 | 0.07 | 0.04 | -0.37 | -0.17 | -0.25 | -0.08 | 0.24 | 0.23 | 0.25 | 0.28 | -0.16 | 0.27 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.17 | -0.74% | 0.80% | 6.4% |
| 2 | -0.36 | 0.07 | -0.69% | 0.58% | 4.6% |
| 5 | -0.39 | 0.00 | -0.75% | 0.50% | 4.0% |
| 10 | -0.41 | -0.05 | -0.80% | 0.45% | 3.5% |
| 20 | -0.45 | -0.12 | -0.88% | 0.39% | 3.1% |
| 40 | -0.46 | -0.16 | -0.89% | 0.33% | 2.6% |
| 60 | -0.45 | -0.16 | -0.86% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.17 | -0.18 | -0.18 | -0.19 | -0.19 | -0.17 | -0.16 | -0.17 | -0.17 | -0.18 | -0.20 | -0.20 | -0.19 | -0.20 | -0.21 | -0.22 | -0.23 | -0.24 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -0.70 | -1.29 | -0.70 | -1.29 | -0.94 | -1.46 |
| 2013 | 0.37 | 1.72 | 1.02 | 1.72 | 1.02 | 1.61 | 1.07 |
| 2014 | -0.56 | -0.28 | -0.97 | -0.28 | -0.97 | -0.32 | -0.85 |
| 2015 | -0.09 | -0.43 | -1.02 | -0.43 | -1.02 | -0.32 | -0.79 |
| 2016 | 0.60 | 2.28 | 1.64 | 2.28 | 1.64 | 2.17 | 1.66 |
| 2017 | -0.44 | 0.60 | -0.05 | 0.60 | -0.05 | 0.86 | 0.35 |
| 2018 | -0.25 | -0.30 | -0.87 | -0.30 | -0.87 | -0.46 | -0.92 |
| 2019 | -0.44 | -0.11 | -0.67 | -0.11 | -0.67 | -0.08 | -0.53 |
| 2020 | -0.54 | -0.58 | -0.98 | -0.58 | -0.98 | -0.74 | -1.05 |
| 2021 | -0.22 | 0.33 | -0.17 | 0.33 | -0.17 | -0.07 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: 297% of the gross P&L (17% of the absolute contributions); top 10 names: 155%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.34% against 0.31%).
- Against the market: long side -0.07% a year (Sharpe -0.03), short side 0.37% (Sharpe 0.21; positive = its names lagged the market); long share -24%. Raw: long 7.81%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 141% | 0.44% | 0.36 | 0.32 |
| high | -41% | -0.13% | -0.09 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.107% | 34.2% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.088% | 28.0% | 335 |
| AVII@2004-01-02 | SRPT | 0.088% | 27.9% | 2225 |
| UAUA@2006-02-02 | UAL | 0.079% | 25.1% | 2517 |
| CLR@2007-05-15 | CLR | 0.070% | 22.4% | 2517 |
| RRC@2004-01-02 | RRC | -0.070% | -22.4% | 2329 |
| OSTK@2004-01-02 | OSTK | 0.065% | 20.6% | 887 |
| NVR@2004-01-02 | NVR | 0.060% | 19.2% | 2517 |
| SM@2004-01-02 | SM | -0.057% | -18.3% | 2281 |
| FAST@2004-01-02 | FAST | 0.057% | 18.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00482 | 199.7% | 0.9634% | 30.8% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00541 | 70.5% | 0.3816% | 12.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00569 | 62.1% | 0.3534% | 11.3% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00488 | -64.0% | -0.3125% | -10.0% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00684 | 43.4% | 0.2971% | 9.5% |  |
| 2020-11-05 | UPWK@2018-10-03 | UPWK | 0.00593 | 43.6% | 0.2583% | 8.3% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.00527 | 48.3% | 0.2546% | 8.1% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.00669 | -36.4% | -0.2435% | -7.8% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00489 | 47.3% | 0.2311% | 7.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00162 | 140.1% | -0.2276% | -7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.09 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **22,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
