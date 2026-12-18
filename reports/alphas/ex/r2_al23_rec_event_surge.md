# r2_al23_rec_event_surge

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months (catalogue main).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.62 / 0.61 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.58 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 113% / 17% / 65% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.25% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.52% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.57 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.57 |
| residual Sharpe after momentum and reversal | 0.62 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.49 |
| rank IC x 100 | 0.20 | 0.12 |
| IC t-stat | 1.21 | 0.81 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.87 |
| Sharpe, gross, best-net half-life | 0.61 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.39 |
| best-net half-life | 20 | 0 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.61 | **0.62** | -0.04 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.60 | 0.61 | -0.04 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | 0.04 | -0.02 | 0.01 | -0.01 | -0.05 | -0.03 | -0.00 | -0.04 | -0.00 | -0.04 | -0.07 | -0.04 | -0.05 | 0.02 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.60 | 1.12% | 0.46% | 3.7% |
| 2 | 0.37 | 0.59 | 1.12% | 0.43% | 3.4% |
| 5 | 0.38 | 0.58 | 1.13% | 0.39% | 3.1% |
| 10 | 0.42 | 0.61 | 1.25% | 0.37% | 2.9% |
| 20 | 0.42 | 0.61 | 1.25% | 0.34% | 2.7% |
| 40 | 0.26 | 0.44 | 0.77% | 0.31% | 2.5% |
| 60 | 0.12 | 0.30 | 0.36% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.20 | 0.22 | 0.22 | 0.17 | 0.13 | 0.16 | 0.15 | 0.15 | 0.18 | 0.17 | 0.16 | 0.13 | 0.15 | 0.14 | 0.15 | 0.13 | 0.17 | 0.22 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.01 | -0.28 | -0.55 | -0.11 | -0.42 | -0.27 | -0.52 |
| 2014 | 0.49 | 0.98 | 0.72 | 0.40 | 0.11 | 1.18 | 0.92 |
| 2015 | 0.40 | 2.72 | 2.50 | 2.67 | 2.40 | 2.54 | 2.34 |
| 2016 | 0.52 | 0.20 | -0.00 | -0.18 | -0.39 | 0.28 | 0.09 |
| 2017 | -0.98 | -1.06 | -1.26 | -0.87 | -1.09 | -1.12 | -1.30 |
| 2018 | 0.39 | -0.12 | -0.35 | 0.01 | -0.25 | -0.06 | -0.28 |
| 2019 | -0.57 | 1.88 | 1.70 | 1.72 | 1.51 | 1.88 | 1.71 |
| 2020 | 0.86 | 1.29 | 1.11 | 1.71 | 1.49 | 1.10 | 0.93 |
| 2021 | 0.69 | 0.02 | -0.17 | 0.15 | -0.07 | 0.06 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.61

- Top 1% of name-days: 113% of the gross P&L (17% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.68% against 1.84%).
- Against the market: long side 1.26% a year (Sharpe 0.28), short side 0.59% (Sharpe 0.12; positive = its names lagged the market); long share 68%. Raw: long 8.15%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.04% | 0.62 | 0.18 |
| mid | 35% | 0.64% | 0.37 | 0.21 |
| high | 9% | 0.16% | 0.08 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.405% | 22.0% | 1616 |
| MNK@2013-07-01 | MNK | 0.376% | 20.4% | 1302 |
| VRX@2004-01-02 | BHC | 0.243% | 13.2% | 2266 |
| WPI@2004-01-02 |  | -0.219% | -11.9% | 1865 |
| MYL@2004-01-02 |  | 0.209% | 11.3% | 1993 |
| LCI@2004-01-02 | LCI | 0.186% | 10.1% | 1639 |
| HTWR@2009-02-25 |  | 0.178% | 9.7% | 820 |
| STJ@2004-01-02 |  | -0.168% | -9.1% | 1028 |
| ABBVw@2012-12-10 | ABBV | -0.162% | -8.8% | 2035 |
| CYBX@2004-01-02 | LIVN | 0.157% | 8.5% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01910 | -60.0% | 1.1460% | 6.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01842 | -54.0% | 0.9949% | 5.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01772 | -51.5% | 0.9119% | 5.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01714 | -44.4% | 0.7613% | 4.1% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01868 | -38.4% | -0.7173% | -3.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01512 | 46.8% | -0.7074% | -3.8% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01830 | 38.3% | -0.7016% | -3.8% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02024 | -33.3% | 0.6731% | 3.7% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.01702 | -36.7% | 0.6246% | 3.4% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.01838 | -33.8% | -0.6206% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 87% of the gross P&L (17% of the absolute contributions); top 10 names: 84%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.66% against 1.81%).
- Against the market: long side 1.20% a year (Sharpe 0.27), short side 0.61% (Sharpe 0.13; positive = its names lagged the market); long share 66%. Raw: long 8.09%, short -6.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 1.10% | 0.67 | 0.18 |
| mid | 34% | 0.62% | 0.35 | 0.20 |
| high | 5% | 0.09% | 0.04 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.387% | 21.4% | 1616 |
| MNK@2013-07-01 | MNK | 0.358% | 19.8% | 1302 |
| MYL@2004-01-02 |  | 0.233% | 12.9% | 1993 |
| IART@2004-01-02 | IART | 0.196% | 10.8% | 2266 |
| LCI@2004-01-02 | LCI | 0.182% | 10.1% | 1639 |
| STJ@2004-01-02 |  | -0.171% | -9.5% | 1028 |
| VRX@2004-01-02 | BHC | 0.168% | 9.3% | 2266 |
| COO@2004-01-02 | COO | 0.158% | 8.7% | 2266 |
| ISRG@2004-01-02 | ISRG | 0.156% | 8.6% | 2266 |
| SPNC@2004-01-02 |  | -0.145% | -8.0% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01823 | -60.0% | 1.0938% | 6.1% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01720 | -54.0% | 0.9287% | 5.1% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01656 | -51.5% | 0.8524% | 4.7% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01395 | -58.7% | 0.8188% | 4.5% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01511 | 52.6% | -0.7948% | -4.4% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01679 | -44.4% | 0.7462% | 4.1% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01792 | -38.4% | -0.6884% | -3.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01470 | 46.8% | -0.6876% | -3.8% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01629 | 38.3% | -0.6246% | -3.5% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.01841 | -33.3% | 0.6122% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.30 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **24,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
