# r2_fc22_profit_crossing__dn_h20_vs

Down-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 20 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events; sized by inverse volatility.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.67 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.67 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -93% / 36% / -52% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.62 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0041 / 0.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.90 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 5.2% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.62 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.31 | 0.42 |
| residual Sharpe after momentum and reversal | 0.67 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.62 |
| rank IC x 100 | 0.31 | 0.51 |
| IC t-stat | 0.47 | 1.08 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.61 |
| Sharpe, gross, best-net half-life | 0.67 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.19 |
| best-net half-life | 5 | 5 |
| style R² | 0.13 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.67 | **0.67** | 0.05 | -0.04 | 0.04 |
| unsmoothed (h0) | 0.31 | 0.28 | 0.04 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.05 | 0.13 | -0.02 | 0.06 | 0.05 | 0.14 | 0.13 | -0.05 | -0.03 | -0.05 | -0.22 | -0.18 | -0.16 | 0.11 | 0.13 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.31 | 0.31 | -0.43% | 0.77% | 6.1% |
| 2 | -0.02 | 0.50 | -0.03% | 0.66% | 5.3% |
| 5 | 0.18 | 0.67 | 0.28% | 0.65% | 5.2% |
| 10 | -0.10 | 0.38 | -0.18% | 0.68% | 5.4% |
| 20 | -1.19 | -0.75 | -2.48% | 0.68% | 5.4% |
| 40 | -0.81 | -0.46 | -1.55% | 0.42% | 3.3% |
| 60 | -0.76 | -0.41 | -1.42% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.27 | 0.18 | 0.35 | 0.49 | 0.25 | 0.45 | 0.34 | 0.12 | -0.39 | -0.29 | 0.07 | 0.34 | -0.12 | 0.32 | 0.26 | 0.80 | 0.81 | 0.73 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.15 | 1.38 | 0.87 | 1.17 | 0.53 | 1.38 | 0.87 |
| 2023 | -0.36 | 0.10 | -0.38 | -0.37 | -0.97 | 0.10 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.67

- Top 1% of name-days: -93% of the gross P&L (36% of the absolute contributions); top 10 names: -52%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.02% against 1.04%).
- Against the market: long side 0.41% a year (Sharpe 0.22), short side 0.60% (Sharpe 0.26; positive = its names lagged the market); long share 40%. Raw: long 2.24%, short -1.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.09% | 0.09 | 0.15 |
| mid | 44% | 0.46% | 0.48 | 0.14 |
| high | 47% | 0.49% | 0.57 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| THS@2005-06-28 | THS | 0.192% | 18.5% | 220 |
| EGLE@2005-06-23 | EGLE | -0.162% | -15.5% | 197 |
| TRGP@2010-12-07 | TRGP | -0.156% | -15.0% | 220 |
| IRWD@2010-02-03 | IRWD | 0.152% | 14.6% | 220 |
| FCBP@2004-01-02 |  | -0.147% | -14.1% | 220 |
| ASH@2004-01-02 | ASH | -0.146% | -14.0% | 220 |
| AMD@2004-01-02 | AMD | -0.143% | -13.7% | 220 |
| PCRX@2011-02-03 | PCRX | -0.142% | -13.6% | 220 |
| PFE@2004-01-02 | PFE | 0.141% | 13.6% | 220 |
| ETSY@2015-04-16 | ETSY | -0.135% | -13.0% | 220 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00297 | 81.7% | -0.2424% | -11.7% |  |
| 2023-12-12 | EGLE@2005-06-23 | EGLE | -0.01263 | 13.0% | -0.1643% | -7.9% |  |
| 2022-11-10 | ETSY@2015-04-16 | ETSY | -0.01020 | 16.1% | -0.1638% | -7.9% |  |
| 2022-11-10 | TSE@2014-06-12 | TSE | -0.01037 | 15.6% | -0.1618% | -7.8% |  |
| 2022-11-10 | MHK@2004-01-02 | MHK | -0.01064 | 14.7% | -0.1565% | -7.6% |  |
| 2023-08-09 | HNI@2004-01-02 | HNI | -0.01210 | 11.7% | -0.1414% | -6.8% |  |
| 2022-11-10 | ENTG@2004-01-02 | ENTG | -0.00913 | 15.2% | -0.1391% | -6.7% |  |
| 2022-11-10 | MORN@2005-05-03 | MORN | -0.01862 | 7.4% | -0.1377% | -6.7% |  |
| 2022-11-10 | EAT@2004-01-02 | EAT | -0.01036 | 12.9% | -0.1332% | -6.4% |  |
| 2022-02-25 | BIO@2004-01-02 | BIO | -0.01830 | 7.2% | -0.1311% | -6.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -27% of the gross P&L (38% of the absolute contributions); top 10 names: -18%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.42% against 0.42%).
- Against the market: long side 0.35% a year (Sharpe 0.22), short side 0.07% (Sharpe 0.04; positive = its names lagged the market); long share 83%. Raw: long 0.71%, short -0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 152% | 0.64% | 0.67 | 0.10 |
| mid | 61% | 0.26% | 0.31 | 0.09 |
| high | -113% | -0.47% | -0.59 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ETSY@2015-04-16 | ETSY | -0.190% | -45.5% | 140 |
| THS@2005-06-28 | THS | 0.155% | 37.0% | 140 |
| IFF@2004-01-02 | IFF | -0.152% | -36.3% | 140 |
| FCBP@2004-01-02 | PACW | -0.145% | -34.6% | 140 |
| BGS@2007-05-23 | BGS | 0.144% | 34.5% | 140 |
| ICE@2005-11-16 | ICE | -0.136% | -32.6% | 140 |
| AMD@2004-01-02 | AMD | -0.136% | -32.5% | 140 |
| AEL@2004-01-02 | AEL | 0.133% | 31.8% | 140 |
| PRAA@2004-01-02 | PRAA | 0.128% | 30.6% | 140 |
| AMCXV@2011-06-16 | AMCX | 0.125% | 30.0% | 140 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-10 | PRAA@2004-01-02 | PRAA | -0.01617 | -19.1% | 0.3086% | 37.1% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00297 | 81.7% | -0.2424% | -29.2% |  |
| 2023-02-21 | AEL@2004-01-02 | AEL | -0.01238 | -13.3% | 0.1648% | 19.8% |  |
| 2022-11-10 | ETSY@2015-04-16 | ETSY | -0.00968 | 16.1% | -0.1554% | -18.7% |  |
| 2022-11-10 | TSE@2014-06-12 | TSE | -0.00982 | 15.6% | -0.1533% | -18.4% |  |
| 2022-11-10 | MHK@2004-01-02 | MHK | -0.01011 | 14.7% | -0.1486% | -17.9% |  |
| 2023-08-09 | HNI@2004-01-02 | HNI | -0.01210 | 11.7% | -0.1414% | -17.0% |  |
| 2023-11-14 | CERT@2020-12-11 | CERT | -0.01218 | 11.3% | -0.1376% | -16.5% |  |
| 2022-03-10 | BGS@2007-05-23 | BGS | -0.02137 | -6.4% | 0.1365% | 16.4% |  |
| 2022-11-10 | ENTG@2004-01-02 | ENTG | -0.00867 | 15.2% | -0.1321% | -15.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.83 | 0.07 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **4,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
