# r2_fl31_voluntary_disclosure_abnormal__sil_v701

FL31 silence, ranked only among the firms it covers (others neutral): -min(sessions since the firm's last Reg FD 8-K (items within 7.01, 9.01) / its median gap between Reg FD 8-K (items within 7.01, 9.01)s over the 480 sessions to that filing, 5), for firms with 6+ Reg FD 8-K (items within 7.01, 9.01)s on rows t-504 .. t-1.

Family FL, catalogue idea FL31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.05** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.05 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1094% / 10% / -1247% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.53 |
| IC t-stat (Newey-West, 10 lags) | 2.27 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -2.57 |
| annual return, net of 5 bps | -1.81% |
| daily turnover | 13.4% |
| cost-model cost a year | 7.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.26% / -0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.05 | 0.09 |
| residual Sharpe after momentum and reversal | 0.05 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.50 |
| rank IC x 100 | 0.19 | 0.15 |
| IC t-stat | 2.27 | 1.53 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.16 |
| Sharpe, gross, best-net half-life | 0.05 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.44 |
| best-net half-life | 0 | 0 |
| style R² | 0.05 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.05 | **0.05** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.05 | 0.05 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.01 | 0.01 | -0.11 | -0.05 | -0.09 | 0.00 | -0.01 | 0.05 | 0.01 | -0.00 | 0.07 | 0.10 | 0.09 | -0.03 | 0.05 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.05 | -1.81% | 1.69% | 13.4% |
| 2 | -0.72 | -0.25 | -2.12% | 1.13% | 9.0% |
| 5 | -0.83 | -0.45 | -2.56% | 0.91% | 7.2% |
| 10 | -0.91 | -0.59 | -2.87% | 0.75% | 5.9% |
| 20 | -0.97 | -0.71 | -3.05% | 0.59% | 4.7% |
| 40 | -1.10 | -0.87 | -3.42% | 0.47% | 3.8% |
| 60 | -1.09 | -0.87 | -3.34% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.15 | 0.11 | 0.11 | 0.09 | 0.12 | 0.11 | 0.08 | 0.09 | 0.09 | 0.10 | 0.07 | 0.09 | 0.04 | 0.09 | 0.13 | 0.16 | 0.13 | 0.10 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.31 | 1.08 | 0.33 | 1.08 | 0.33 | 1.08 | 0.33 |
| 2023 | 0.08 | -0.82 | -1.45 | -0.82 | -1.45 | -0.82 | -1.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.05

- Top 1% of name-days: -1094% of the gross P&L (10% of the absolute contributions); top 10 names: -1247%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.28% against 0.13%).
- Against the market: long side 0.26% a year (Sharpe 0.07), short side -0.28% (Sharpe -0.08; positive = its names lagged the market); long share -1306%. Raw: long 1.18%, short -1.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 473% | 0.62% | 0.33 | 0.35 |
| mid | -1040% | -1.36% | -0.80 | 0.29 |
| high | 667% | 0.88% | 0.51 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 |  | -0.471% | -358.8% | 81 |
| VRX@2004-01-02 | BHC | -0.442% | -336.9% | 340 |
| ICPT@2012-10-11 |  | 0.431% | 328.5% | 353 |
| PLUG@2004-01-02 | PLUG | -0.410% | -312.4% | 390 |
| ZYME@2017-04-28 | ZYME | -0.381% | -290.4% | 501 |
| HSAC@2019-06-21 | IMVT | -0.338% | -257.5% | 223 |
| HE@2004-01-02 | HE | -0.332% | -253.1% | 501 |
| TALO@2018-05-10 | TALO | 0.307% | 234.0% | 501 |
| SAVE@2011-05-26 | SAVE | -0.304% | -231.5% | 501 |
| AERI@2013-10-25 |  | 0.303% | 231.0% | 231 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00429 | 259.7% | -1.1130% | -426.7% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00690 | 97.0% | -0.6695% | -256.7% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00757 | 81.7% | -0.6185% | -237.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | -0.00806 | 68.4% | -0.5510% | -211.2% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00941 | 52.2% | -0.4914% | -188.4% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.01016 | 44.6% | 0.4533% | 173.8% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.00805 | -44.3% | 0.3565% | 136.7% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00444 | 79.2% | -0.3519% | -134.9% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | -0.00631 | -50.6% | 0.3193% | 122.4% |  |
| 2022-07-28 | VRX@2004-01-02 | BHC | 0.00719 | -41.2% | -0.2967% | -113.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **3,200**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
