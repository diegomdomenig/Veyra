# r2_ea24_surp_carry_next_window__small

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), less liquid half of the universe (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.12** |
| Sharpe, gross, unsmoothed | -0.82 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.83 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.06 / -0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 17% / 434% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | -0.0036 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 4.1% |
| cost-model cost a year | 2.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.80% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 61% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.82 | -0.98 |
| residual Sharpe after momentum and reversal | 0.09 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.30 |
| rank IC x 100 | 0.01 | -0.08 |
| IC t-stat | 0.08 | -0.65 |
| P&L t-stat, gross, unsmoothed | -1.27 | -1.45 |
| Sharpe, gross, best-net half-life | 0.12 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.12 | **0.09** | 0.10 | -0.06 | 0.05 |
| unsmoothed (h0) | -0.82 | -0.83 | 0.16 | -0.26 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.06 | -0.15 | 0.14 | -0.03 | -0.06 | 0.14 | 0.18 | -0.02 | 0.09 | -0.06 | -0.18 | 0.15 | -0.13 | 0.06 | 0.16 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | -0.82 | -12.40% | 4.91% | 39.0% |
| 2 | -0.39 | -0.04 | -3.34% | 2.84% | 22.5% |
| 5 | -0.56 | -0.04 | -2.31% | 1.93% | 15.3% |
| 10 | -0.61 | -0.09 | -2.09% | 1.53% | 12.2% |
| 20 | -0.64 | -0.28 | -1.74% | 0.72% | 5.7% |
| 40 | -0.34 | -0.03 | -0.90% | 0.56% | 4.5% |
| 60 | -0.16 | 0.12 | -0.44% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.07 | 0.04 | -0.01 | 0.27 | 0.19 | 0.14 | 0.18 | 0.17 | 0.18 | 0.11 | 0.20 | 0.08 | 0.00 | -0.16 | 0.06 | -0.10 | -0.09 | -0.14 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.02 | -1.76 | -2.07 | -0.89 | -1.42 | -1.76 | -2.07 |
| 2023 | -0.00 | 1.63 | 1.37 | -0.75 | -1.32 | 1.63 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.12

- Top 1% of name-days: 4% of the gross P&L (17% of the absolute contributions); top 10 names: 434%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.15% against 0.32%).
- Against the market: long side 1.08% a year (Sharpe 0.43), short side -0.80% (Sharpe -0.32; positive = its names lagged the market); long share 389%. Raw: long 2.00%, short -1.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.09% | -0.04 | 0.64 |
| mid | 122% | 0.39% | 0.29 | 0.35 |
| high | 7% | 0.02% | 0.11 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | 0.836% | 258.6% | 49 |
| RETA@2016-05-26 |  | 0.546% | 168.9% | 439 |
| YEXT@2017-04-13 | YEXT | -0.449% | -138.9% | 206 |
| EVA@2015-04-29 | EVA | 0.417% | 128.9% | 377 |
| EBS@2006-11-15 | EBS | 0.353% | 109.2% | 419 |
| CDXS@2010-04-22 | CDXS | -0.303% | -93.9% | 252 |
| CUTR@2004-03-31 | CUTR | 0.291% | 90.1% | 461 |
| TPTX@2019-04-17 |  | -0.280% | -86.6% | 168 |
| BAND@2017-11-10 | BAND | -0.259% | -80.1% | 501 |
| PTGX@2016-08-11 | PTGX | 0.252% | 78.1% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00693 | 259.7% | 1.7989% | 279.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00305 | 198.9% | 0.6062% | 94.3% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | 0.02156 | -27.9% | -0.6007% | -93.5% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00405 | 118.4% | -0.4789% | -74.5% |  |
| 2023-03-07 | PTGX@2016-08-11 | PTGX | 0.00634 | 51.9% | 0.3293% | 51.2% |  |
| 2023-05-08 | NSSC@2004-02-24 | NSSC | 0.01332 | 23.6% | 0.3147% | 49.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00241 | 124.8% | -0.3010% | -46.8% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00411 | 65.6% | -0.2693% | -41.9% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00364 | -67.2% | 0.2448% | 38.1% |  |
| 2022-05-06 | BRBR@2019-10-17 | BRBR | 0.01431 | 17.1% | 0.2442% | 38.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.82

- Top 1% of name-days: 73% of the gross P&L (26% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe -0.84 (return a year -7.09% against -7.38%).
- Against the market: long side -1.66% a year (Sharpe -0.21), short side -5.74% (Sharpe -0.64; positive = its names lagged the market); long share 22%. Raw: long -2.31%, short -5.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | -5.73% | -0.75 | 0.31 |
| mid | 22% | -1.64% | -0.33 | 0.15 |
| high | -0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| YEXT@2017-04-13 | YEXT | -2.579% | 35.0% | 12 |
| RUBI@2014-04-02 | MGNI | -2.299% | 31.2% | 45 |
| METH@2004-01-09 | MEI | 2.172% | -29.4% | 15 |
| PTGX@2016-08-11 | PTGX | 2.070% | -28.1% | 44 |
| PHR@2019-07-18 | PHR | 1.655% | -22.4% | 8 |
| GRPN@2011-11-04 | GRPN | 1.331% | -18.1% | 46 |
| PLCE@2004-01-02 | PLCE | -1.189% | 16.1% | 20 |
| CTRN@2005-05-18 | CTRN | -1.174% | 15.9% | 9 |
| ANF@2004-01-02 | ANF | -1.158% | 15.7% | 4 |
| ATKR@2016-06-10 | ATKR | 1.094% | -14.8% | 4 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-07 | PTGX@2016-08-11 | PTGX | 0.07147 | 51.9% | 3.7100% | -25.3% |  |
| 2023-09-07 | METH@2004-01-09 | MEI | -0.16123 | -22.2% | 3.5848% | -24.4% |  |
| 2023-09-07 | YEXT@2017-04-13 | YEXT | 0.11536 | -27.9% | -3.2144% | 21.9% |  |
| 2022-09-01 | NTNX@2016-09-30 | NTNX | 0.09638 | 29.1% | 2.8079% | -19.1% |  |
| 2023-09-07 | PHR@2019-07-18 | PHR | -0.12480 | -22.1% | 2.7593% | -18.8% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.03983 | 65.6% | -2.6114% | 17.8% |  |
| 2022-11-18 | ATKR@2016-06-10 | ATKR | 0.16428 | 15.3% | 2.5110% | -17.1% |  |
| 2023-05-24 | ANF@2004-01-02 | ANF | -0.06991 | 31.1% | -2.1725% | 14.8% |  |
| 2022-11-29 | CTRN@2005-05-18 | CTRN | -0.07204 | 27.5% | -1.9779% | 13.5% |  |
| 2023-09-07 | VRNT@2004-01-02 | VRNT | 0.09897 | -19.4% | -1.9237% | 13.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.01 | nan |

## Trials

Trials in this window, every evaluation counted: **4,502**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
