# r2_in1_buy_scaled__vol

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size LB, decayed over 40 sessions, sized by inverse volatility.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.20 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 852% / 18% / 165% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.52 |
| Sharpe, net of the cost model ($100M) | -0.86 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / -0.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.20 | 0.36 |
| residual Sharpe after momentum and reversal | 0.33 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.42 |
| rank IC x 100 | 0.28 | 0.01 |
| IC t-stat | 2.10 | 0.06 |
| P&L t-stat, gross, unsmoothed | 0.58 | 1.12 |
| Sharpe, gross, best-net half-life | -0.09 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.20 | **0.33** | -0.14 | 0.04 | 0.23 |
| unsmoothed (h0) | 0.20 | 0.33 | -0.14 | 0.04 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.19 | -0.20 | -0.15 | 0.11 | -0.06 | -0.53 | -0.11 | -0.33 | -0.11 | 0.39 | 0.37 | 0.32 | 0.39 | -0.26 | 0.51 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 0.20 | -1.00% | 1.03% | 8.2% |
| 2 | -0.71 | 0.04 | -0.98% | 0.78% | 6.2% |
| 5 | -0.64 | 0.02 | -0.88% | 0.66% | 5.2% |
| 10 | -0.59 | -0.01 | -0.83% | 0.56% | 4.4% |
| 20 | -0.56 | -0.05 | -0.79% | 0.47% | 3.7% |
| 40 | -0.52 | -0.07 | -0.74% | 0.40% | 3.2% |
| 60 | -0.52 | -0.09 | -0.75% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.26 | 0.28 | 0.26 | 0.26 | 0.26 | 0.26 | 0.27 | 0.25 | 0.28 | 0.27 | 0.28 | 0.27 | 0.27 | 0.23 | 0.25 | 0.23 | 0.23 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.42 | -1.67 | -0.42 | -1.67 | -0.12 | -0.78 |
| 2013 | 0.67 | 2.11 | 0.84 | 2.11 | 0.84 | 1.29 | 0.59 |
| 2014 | 0.28 | -0.69 | -1.95 | -0.69 | -1.95 | -1.30 | -2.01 |
| 2015 | -0.10 | -1.39 | -2.31 | -1.39 | -2.31 | -0.32 | -0.77 |
| 2016 | -0.50 | 1.38 | 0.46 | 1.38 | 0.46 | 1.69 | 1.20 |
| 2017 | 0.50 | -0.35 | -1.40 | -0.35 | -1.40 | -0.11 | -0.70 |
| 2018 | 0.50 | 0.59 | -0.47 | 0.59 | -0.47 | -0.80 | -1.30 |
| 2019 | 1.03 | 1.28 | 0.34 | 1.28 | 0.34 | 1.17 | 0.79 |
| 2020 | 0.40 | -1.07 | -1.69 | -1.07 | -1.69 | -1.22 | -1.49 |
| 2021 | -0.02 | 1.47 | 0.57 | 1.47 | 0.57 | -0.16 | -0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.20

- Top 1% of name-days: 852% of the gross P&L (18% of the absolute contributions); top 10 names: 165%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.43% against 0.28%).
- Against the market: long side 0.39% a year (Sharpe 0.21), short side -0.13% (Sharpe -0.11; positive = its names lagged the market); long share 147%. Raw: long 8.27%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 167% | 0.46% | 0.56 | 0.33 |
| mid | -29% | -0.08% | -0.10 | 0.31 |
| high | -39% | -0.11% | -0.15 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.058% | 21.1% | 2517 |
| FAST@2004-01-02 | FAST | 0.058% | 21.0% | 2517 |
| WD@2010-12-15 | WD | 0.057% | 20.6% | 1616 |
| AXK@2004-01-02 | AXDX | 0.049% | 17.7% | 1302 |
| ASPS@2009-08-10 | ASPS | 0.042% | 15.2% | 2223 |
| ORI@2004-01-02 | ORI | 0.040% | 14.7% | 2517 |
| HEI@2004-01-02 | HEI | 0.039% | 14.1% | 2517 |
| VBTX@2014-10-09 | VBTX | 0.038% | 13.8% | 756 |
| BHL@2004-01-02 | BHLB | 0.037% | 13.3% | 1048 |
| LLY@2004-01-02 | LLY | 0.036% | 13.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00262 | 95.1% | 0.2494% | 9.0% |  |
| 2017-01-25 | VIVO@2004-01-02 | VIVO | 0.00930 | -22.2% | -0.2063% | -7.5% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.00574 | -34.4% | -0.1974% | -7.2% |  |
| 2017-11-02 | NWL@2004-01-02 | NWL | 0.00661 | -26.8% | -0.1772% | -6.4% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00271 | -62.3% | -0.1690% | -6.1% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.00382 | -36.0% | -0.1375% | -5.0% |  |
| 2015-08-07 | LXU@2004-01-02 | LXU | 0.00383 | -34.4% | -0.1318% | -4.8% |  |
| 2019-05-06 | SBGI@2004-01-02 | SBGI | 0.00371 | 34.5% | 0.1283% | 4.7% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00205 | 62.1% | 0.1276% | 4.6% |  |
| 2012-10-26 | RGS@2004-01-02 | RGS | 0.00747 | -16.3% | -0.1215% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.30 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **14,072**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
