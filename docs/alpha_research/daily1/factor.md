# Notebook: factor (common factors, macro, conditions)

## What I believe now
(last change: cycle 21)

- **Who takes a stock over and who sells it short says something slowly** (cycles 16 to 21). #394, mean of ranks of the shift from other institutions to hedge funds and the short share of half a year: 1.40 gross, 1.26 after styles, 4% turnover, net 0.98 at 5 bps, 2020-23 1.01. Fairly sure of the shift: its own predictions held and the controls have the other sign or nothing. Less sure of the size: both parts were chosen on the same years. Ownership in few hands is only a style.
- **Indebted companies go on with the market after large moves**, for some days (#79, #197, best as an event of 5% with half-life 5: 1.13 at 6% turnover, 12 bps per dollar). Sure that it is there and about debt. **No longer believed: that it is fear of default.** Companies near trouble are not later than sound ones.
- It is no family: oil, rates and the own industry are not followed late.
- **Styles built from company figures and prices can be forecast one day ahead** (#24, #106, #107). Too fast to trade alone.
- **Reversal is paid only when the stocks' own returns are spread wide, or after large market moves** (#281, calm control #282: 0.02). Smoothed by 10 days it earns 11 bps per dollar.
- The common news before 09:25 is only partly in the opening auction (#25, #69, #98). Not tradable alone.
- No longer believed: style momentum beyond a day, calendar of styles, PCA factor momentum, changes and risk of exposures, macro trends, slow credit measures, insiders, amount of shares short, shares not delivered, new debt.

## Cycle 1: do factor returns have a structure in time?

**Question.** Does what profitable, cheap, indebted ... stocks earned lately go on, so that exposures times recent factor returns say something about stocks?
**Reason.** Baskets are traded slowly (funds rebalance over days and weeks), and news about a kind of company reaches some stocks late. On the other side: those who supply liquidity to the baskets.
**Looked at before the test** (own analysis, 2012-2023, `a1.py`): daily returns of the 15 styles, 56 industries, 15 statistical factors, each over its own volatility.

| Timing rule (past sum times next day, all factors added) | styles that are not neutralised away | industries | 15 PCA factors |
|---|---|---|---|
| past 1 day | 1.49 (1.33 / 1.64) | 0.20 | 0.19 |
| past 5 | 0.98 | 0.14 | 0.12 |
| days 2 to 5 only | 0.46 | 0.05 | 0.05 |
| past 21 | 0.98 (0.90 / 1.05) | 0.45 | 0.24 |
| past 252 without 21 | 0.42 | 0.48 | -0.24 |
| years 2 and 3 | 0.04 | 0.02 | -0.31 |

(Sharpe, no costs, both halves in brackets.) The one-day autocorrelation is 0.04 to 0.08 in gprof, rev21, eyield, mom, growth, leverage and about 0 in beta, size, volatility, market, and in industries and PCA factors.

**Expected of the lab's test:** 1 day about 1.0 with very high turnover, 21 days 0.6, 252 days 0.4, PCA nothing. Wrong if 21 days is 0.3 or less: then the persistence does not survive the change from regression portfolios to ranked stocks.

**Result.**

| Test | Auction | Window | Sharpe | t | Turnover | What else |
|---|---|---|---|---|---|---|
| #24 | close | today to 15:45 | 1.10 | 3.8 | 134% | both sides, mostly the liquid two thirds, after styles 1.26 |
| #25 | open | 04:00 to 09:25 | **3.32** | 9.5 | 134% | every year 1.8 or more; traded at 09:35 still 1.51; liquid third 1.55 |
| #26 | close | 5 days | 0.42 | 1.5 | | |
| #27 | close | 21 days | 0.18 | 0.6 | | |
| #28 | open | 21 days | 0.77 | 2.7 | 41% | 09:35: 0.42; it holds the morning of #25 as well |
| #29 | close | 252 days | 0.62 | 2.2 | 17% | 2020 and 2015 |
| #30 | close | 3 years (control: lasting premium) | 0.50 | 1.8 | | |
| #31 | close | 21 days, 15 PCA factors | -0.05 | -0.2 | | |

**Where the one-day persistence comes from** (`a2.py`; style returns measured in one third of the stocks by dollar volume, used in another): liquid stocks today forecast the illiquid tomorrow (1.65), and themselves (0.95). Day to next day goes on (0.68 to 1.50), night to next night hardly. On the same day the night's style returns go on during the day (0.73 to 1.18).

**What it means.** Persistence of styles is real and short: a day, not a month. 21 days failed (0.18, I expected 0.6): the Sharpe of the regression portfolios came from the day just before. Statistical factors have none. The surprise is the open: what the styles did before 09:25 goes on after the auction in all stocks. The long windows (252 days, 3 years) are weak and much the same: a lasting premium, not timing.

## Cycle 2: what the factors did before 09:25 (follows the surprise of #25)

**Question.** Does the auction hold only a part of the common news of the night? And which news: styles, industries, statistical factors, bonds and oil?
**Reason.** Few stocks trade before 09:30. Orders for the auction of the others were placed without what the traded ones say. **Wrong if** only stocks without a trade show it (then it is a stale price and nothing more), or if nothing is left at 09:35.

| Test (all open) | What | Sharpe | t | at 09:35 | low / mid / high liquidity | Industry-neutral only |
|---|---|---|---|---|---|---|
| #25 | styles before 09:25 | 3.32 | 9.5 | 1.51 | 2.25 / 2.35 / 1.55 | 1.55 |
| #66 | the same, only stocks not traded yet | 3.40 | 9.5 | 1.69 | 2.67 / 1.94 / 1.13 | 2.06 |
| #67 | the same, only stocks that have traded | 2.74 | 8.6 | 1.33 | 1.26 / 1.96 / 1.75 | 1.38 |
| #68 | styles less own move | 2.30 | 6.4 | 1.40 | 1.32 / 1.05 / 0.89 | |
| #69 | 15 PCA factors | **3.58** | 11.9 | 1.27 | 2.30 / 3.10 / 2.41 | 1.88 |
| #70 | industries (not neutral to them) | 3.46 | 11.9 | 0.81 | 4.20 / 3.28 / 1.46 | |
| #72 | betas to TLT, HYG, USO, GLD times their move | 1.80 | 6.1 | 0.81 | 1.30 / 1.68 / 1.46 | |
| #73 | control: styles before 09:25 of the day before | 0.17 | 0.6 | 0.14 | | |
| #71 | close: TLT, HYG, USO, GLD from the close to 15:45 | 0.27 | 1.0 | | | |

Turnover 131% to 161% a day for all. Every year positive for #25, #66, #67, #69, #70.

**What it means.** The story holds: every kind of common news of the night is only partly in the auction price, in traded and untraded stocks, in all liquidity groups, in every year. More than half of it is over at 09:35, and it is gone the next day. At 15:45 the same macro news is worth nothing. It is large (11% to 13% a year, t 12) but it trades the whole book every day: about 3 bps per dollar traded. So its use is the choice of *when* to trade something slower, or only the days and stocks with a large expected move.

How much of an expected move (PCA factors, `a6.py`) is where, in bps, 2012-2023: expected 20-30: night 10, auction to next auction 3.7; 50-75: night 26, then 7.9; 100-200: night 63, then 12.9; above 200: night 167, then 10.9. So the auction price holds most of it, and what is left grows with the expected move only up to about 100 bps. A quarter of the stock-days have an expected move above 50 bps and earn 8 to 13 bps, about the cost of going in and out.

## Cycle 3: indebted companies follow the market late

**Question.** Do some series forecast styles (lead and lag)? I looked at all pairs of 16 styles and 7 funds as forecasters (`a3.py`): over 20% of the pairs have |t| > 2 in each half, and the t of the two halves correlate 0.48 (1 day), 0.41 (5 and 21 days). So there is a lasting structure. The strongest: **the market of the days before forecasts the leverage style** (t 4 to 6 in both halves, for 1, 5 and 21 days). In `a4.py`: it is there for days 1 to 10 and not for earlier weeks, in all three liquidity groups, after rises (style's Sharpe +1.15) and after falls (-1.49), in each year but 2017 and 2021. Smaller and for one day only: liquidity and btop follow the market, mom and gprof go against it ("junk goes on for a day").
**Reason.** When the market rises, debt gets safer and the equity of indebted companies should gain. Owners of single stocks wait for credit spreads and the news of the company. **Caution:** found by looking at all years first, so the lab's number is no fresh evidence; the controls are.

| Test | Auction | What | Sharpe | t | After styles | Turnover |
|---|---|---|---|---|---|---|
| #79 | close | liabilities/assets times the market's 10 days | **1.56** | 5.0 | 1.82 | 28% |
| #80 | open | the same | 1.38 (09:35: 1.32) | 4.3 | 1.58 | 32% |
| #81 | close | times the market's 21 days | 1.10 | 3.5 | 1.47 | 19% |
| #83 | close | times 10 days of HYG | 1.24 | 4.0 | 1.45 | 28% |
| #82 | close | control: times the market of days 22 to 42 | -0.09 | -0.3 | | |
| #84 | close | control: times 10 days of TLT | -0.31 | -1.0 | | |
| #85 | close | control: leverage alone | 0.16 | 0.5 | | |
| #86 | close | the delay measured stock by stock (beta to the market of 10 days before) | -0.04 | -0.1 | | |

#79 is positive in all 12 years and lives in the liquid two thirds (1.24 and 1.30, least liquid 0.75). All controls are empty. Measured stock by stock the delay is noise: the exposure knows it, the stock's own past does not.

(Cycle 2, continued) #98, mean rank of styles, PCA factors and funds before 09:25: **3.86** (t 11.6), 09:35: 1.71, every liquidity group 2.5 or more, worst year 2.5. #102, only 5 PCA factors: 2.77 against 3.58 with 15: the smaller common moves count. #99, only expected moves above 50 bps: 2.79, 15% a year at 175% turnover, no better per dollar. Net of 5 bps all are below zero (#98: -1.03). This is no book of its own, it is a rule for when to trade another one at the open.

## Cycle 4: do exposures themselves say something?

**Question.** Is a stock whose exposures grow or change, or that falls more than it rises with the market, cheaper or dearer than others? **Expected:** growing beta, own risk and unexplained share are followed by low returns (attention), downside risk is paid. Small numbers, 0.3 to 0.6.

| Test (close) | What | Sharpe | t | Turnover |
|---|---|---|---|---|
| #108 | beta 63 days less 252 days, sold | 0.17 | 0.6 | 13% |
| #109 | beta on falling less rising days | 0.44 (after styles -0.25) | 1.3 | 7% |
| #110 | beta to VIX, sold | 0.35 | 1.2 | 7% |
| #111 | unexplained share, 63 against 252 days, sold | -0.05 | -0.2 | 11% |
| #112 | own risk of a month over that of half a year, sold | -0.07 | -0.2 | 18% |
| #113 | dollar volume over market cap | 0.50 (after styles -0.23; 2020 alone 2.9) | 1.7 | 5% |
| #114 | how far the styles moved in 63 days, sold | 0.12 | 0.4 | 20% |

**What it means.** Nothing. Exposures, their change and their risk say nothing about single stocks once beta, size and volatility are out. I drop this line.

**How general is the late following?** (`a7.py`, after the test) 20 styles against the market, TLT, HYG, USO and GLD jointly, by lag, t in both halves: for days 1 to 10 only the pair market and leverage stands out (2.3 / 3.5). Of 100 pairs the t of the two halves don't agree otherwise (correlation -0.23), nor do those of 56 industries (0.07). So there is no general late following of macro news by styles; the many pairs of `a3.py` were one thing seen through many series (the market). Leverage is one of 100 pairs I could have picked: a combined t near 4 is still clearly more than the best of 100 by luck (about 2.6), but not "t 5".
In the literature (search summaries only): credit default swaps price common news slowly and follow stocks (Marsh and Wagner), bonds follow stocks (Kwan 1996). That fits a story in which the owners of indebted stocks wait for the credit market. I found no paper on the stocks themselves.

**Size of the market's move** (`a8.py`, P&L of #79 by |market of 9 days|): smallest quarter Sharpe 0.9, then 1.1, 1.1, and **2.8 in the quarter above 3.7%** (4.1 / 2.5 in the halves). After rises 1.7, after falls 1.5. The bigger the news, the more is left to follow. That also says how to trade less: only after large moves.

## Cycle 5: what the market and macro series say about the styles of tomorrow, without choosing

**Question.** Leverage was chosen after looking at all years. Does a rule that chooses by itself work: each style's next day regressed on series of today over the last three years, the slopes times today's values times exposures? The styles' average returns are left out. **Expected:** about 1.0 for the market of today, the 9 days before add a little (leverage).

| Test | Auction | Forecasters | Sharpe | t | Worst year | Turnover | After other tests |
|---|---|---|---|---|---|---|---|
| #106 | close | market of today | **1.48** | 5.5 | 0.3 | 106% | 1.36 |
| #107 | close | market, HYG, TLT, USO, GLD of today | **1.66** | 6.6 | 0.1 | 131% | 1.68 |
| #103 | close | market of today and of 9 days before | 1.36 | 4.9 | 0.2 | 97% | 1.19 |
| #104 | open | the same (today = before 09:25) | 1.11 (09:35: 0.90) | 3.9 | -0.2 | 65% | 1.06 |
| #105 | close | 9 days before only | 0.29 | 1.0 | | 44% | |

**What it means.** One day ahead the styles can be forecast from what the market and macro series did today, by a rule fitted on the past only: this is clean evidence. Beyond one day the rule finds nothing: too much noise in three years to see even leverage. So the late following of leverage over ten days is the exception, and rests on the story, the dose (larger moves, more to follow) and the controls.

## Cycle 6: is it about credit?

**Question.** Is the late following of indebted stocks about credit risk, or about any kind of dull stock with many liabilities? **Expected if credit:** financial debt and interest show it, liabilities without debt (suppliers, prepaid revenue, pensions) don't.

| Test (close) | Exposure, times the market | Sharpe | t | After styles | Turnover |
|---|---|---|---|---|---|
| #79 | liabilities/assets, 10 days | 1.56 | 5.0 | 1.82 | 28% |
| #144 | debt/assets, 10 days | 1.04 | 3.4 | 1.31 | 28% |
| #147 | interest/assets, 10 days | 1.29 | 4.5 | 1.52 | 28% |
| #146 | debt/(debt + market cap), 10 days | 0.89 | 3.0 | 1.18 | 29% |
| #145 | control: liabilities without debt/assets, 10 days | **0.28** | 1.0 | 0.19 | 28% |
| #148 | neighbour: liabilities/assets, 5 days | 1.38 | 4.5 | 1.55 | 41% |
| #149 | junk mix (indebted, traded, cheap, losers, unprofitable), today's market | 1.70 | 6.1 | 1.74 | 103% |
| #150 | the same at the open, market before 09:25 | 0.94 | 3.5 | 0.98 | 97% |

**What it means.** The control is empty and all three measures of debt work: it is about credit. Costs: all of them earn only about 5 bps per dollar traded, so net of 5 bps a side they are about zero or below (#79: -0.21). The junk mix was put together after seeing its parts; the honest number for the same thing is #106 (1.48).

## Cycle 7: the short side

**Question.** Does the daily share of short volume forecast, and is it the stock's own part or the part that is a style? **Expected:** the own part.

| Test | Auction | What | Sharpe | t | Turnover | Net at best half-life | By year |
|---|---|---|---|---|---|---|---|
| #151 | close | short share of 21 days, sold | 1.02 | 3.4 | **11%** | **0.59 at 40** | 1.0 to 3.6 until 2017, then -0.7 to 1.7 |
| #152 | close | own part, without 15 styles | 0.73 | 2.4 | 12% | 0.49 at 40 | -1.1 in 2020 |
| #153 | close | the part styles explain | 0.72 | 2.3 | 16% | 0.23 at 5 | |
| #154 | close | 5 days less 63 days, sold | 0.34 | 1.1 | 38% | | 2.3 in 2017, -2.4 in 2023 |
| #155 | open | the same | 1.62 (09:35: 1.46) | 5.0 | 38% | | 1.6 to 5.1 until 2019, 0.8, **-0.8, -1.7, -2.0** in 2021-2023 |

**What it means.** Both parts forecast, neither is the whole. The slow level is one of the few slow signals here that survives costs, and it is in the liquid third (0.92). But it faded after 2017. The quick change turned its sign after 2020, at both auctions: the meaning of the number changed. My guess, not tested: the file holds trades off the exchanges, where wholesalers sell short to private buyers, so since 2020 a rise means that private people buy. I would not use the quick form.

## Cycle 8: slower credit news, and macro trends in general

**Question.** If credit is priced late, do the level of fear and the change of credit spreads do the same as the market's last ten days, only slower? And do macro trends go on in general (betas to funds times their past month or year)?

| Test (close) | What | Sharpe | t | After styles | Turnover |
|---|---|---|---|---|---|
| #156 | leverage times minus the place of VIX in its year | 0.57 | 1.9 | 0.84 | 20% |
| #157 | leverage times minus the place of VIX over 3-month VIX | 0.45 | 1.5 | 0.75 | 27% |
| #158 | leverage times minus the change of the Baa spread in 21 days | 0.62 | 2.0 | 0.94 | 17% |
| #159 | betas to TLT, HYG, USO, GLD times their last 21 days | -0.36 | -1.2 | 0.08 | 31% |
| #160 | the same, last year without the last month | 0.19 | 0.7 | -0.19 | 11% |

**What it means.** The slower credit measures all have the right sign and are all weaker than the market's ten days, and nothing is left of them after other tests: it is the fresh move of the market that is followed late, not the state of fear. Macro trends are worth nothing for stocks.

**The news before 09:25 as a rule when to trade** (`a10.py`, own simple simulation, not the lab: opening prices, 5 bps a side, a slow book of momentum, gross profit and earnings yield, 2012-2023). Each stock is traded to its target only when the common news of the morning (styles and PCA factors) points the same way as the trade.

| Rule | Gross | Turnover | Net | Net, halves |
|---|---|---|---|---|
| every day to the target | 0.89 | 6.3% | 0.63 | 0.92 / 0.50 |
| a fifth of the way each day | 0.78 | 2.3% | 0.68 | 0.92 / 0.58 |
| only when the news agrees | 0.99 | 4.4% | 0.81 | 1.12 / 0.67 |
| only when it agrees by a deviation | 0.96 | 2.5% | **0.86** | 1.10 / 0.76 |
| control: news of the day before, a deviation | 0.82 | 2.5% | 0.71 | 0.95 / 0.60 |

At the same turnover the news is worth 0.46% a year on 6.3 times the book traded, about 7 bps per dollar traded: more than the assumed cost of 5. By #98 about half of it is in the opening print (1.71 at 09:35), and the simulation does not model the auction's size. The seven rows are all I tried.

## Cycle 9: together, and only when it matters

| Test | Auction | What | Sharpe | t | After styles | Turnover | Net, best half-life |
|---|---|---|---|---|---|---|---|
| #194 | close | mean rank of #24 (styles of today go on) and #107 (macro series of today) | **1.90** | 6.3 | 2.05 | 132% | -0.58 |
| #195 | close | #107 for 15 PCA factors | 0.34 | 1.1 | | 133% | |
| #196 | close | #107 for industries, not neutral to them | 0.46 | 1.6 | | 126% | |
| #197 | close | leverage, direction of the last 10-day market move of 3% or more, held 10 days | 1.08 | 3.4 | 1.38 | **12%** | 0.25 at 0 |
| #200 | open | the same | 1.13 (09:35: 1.15) | 3.5 | 1.33 | 13% | 0.19 at 0 |

**What it means.** The two one-day reasons add up (1.10 and 1.66 give 1.90; liquid two thirds 1.35 each, 11 of 12 years). Only styles built from figures and prices of companies can be forecast, not industries and statistical factors: consistent with #31 and `a1.py`. Waiting for large moves halves the turnover of the leverage alpha and keeps two thirds of the Sharpe; per dollar traded it earns 7 bps instead of 5. At the open nothing is lost until 09:35.

(After the coordinator's note: half spreads measured at the open are about 20 bps at 09:30-09:35 and 9 bps until 10:00, 3 bps before the close. So the 7 bps per dollar of the timing rule in cycle 9 and `a10.py` hold only for orders filled in the auction itself; a book that can choose should trade at the close. I don't go deeper at the open.)

## Cycle 10: do conditions say when alphas earn?

**Question.** Do volatility, dispersion, the market's trend or an alpha's own recent success tell when the lab's alphas earn? `a11.py`: stored P&L of 12 alphas of all areas, 10 conditions known the day before, top against bottom third: 120 cells, each in both halves. **Expected:** reversal yes (pay for liquidity), fundamentals no.

- The cells agree between the halves (correlation of t 0.40; mean t² 2.5 and 2.1, 1 would be luck). Conditions matter.
- **Dispersion of the stocks' own returns in the last month against its past year** is the best of them, for all kinds of reversal (t of the difference 2.5 to 4.2, both halves) and for the cash surprise (3.7). Sharpe in the lowest / middle / highest third (`a12.py`): plain 5-day reversal -1.1 / 1.1 / 1.7; slow reversal #184 0.6 / 1.6 / 2.1; cash surprise #133 1.3 / 2.3 / 3.2. It is not only the reporting season: reversal is 3.7 in the first months of quarters, too, when dispersion is high.
- **Size of the market's last ten days**: reversal (3.0 to 3.4) and the leverage alpha (3.6). Both together: #184 earns 3.2 bps a day against 0.2 in calm times, #79 3.2 against 0.7.
- VIX says the same but less. The market's direction matters for momentum and profit change (bad after rises). An alpha's own P&L of the last month or half year says little and not the same in both halves.
- Nothing for the leads of peers, short share (fades) and yearly factor momentum.

The test in the lab follows with a simple reversal of my own (10 days of what 15 PCA factors leave). **Expected:** only with high dispersion 1.5 or more, low dispersion about 0. Wrong if calm earns half of it.

**Debt measures together** (close): #246 mean of three measures times the market's 10 days 1.47, #247 without banks, insurers and property 1.53, #248 only after large moves 1.06. All copies of #79 and #197: the mean adds nothing, and the effect is not one of the financial companies. I keep the plain forms.

## Cycle 11: two things I had seen in style returns that did not hold in stocks

| Test | Auction | What | Sharpe | t |
|---|---|---|---|---|
| #242 | close | styles in the direction of their last 5-day move beyond 2 deviations, held 10 days | 0.15 | 0.5 |
| #243 | open | the same | 0.34 | 1.1 |
| #244 | close | control: moves below 1 deviation | 0.46 | 1.5 |
| #245 | close | styles of today, only those beyond 1 deviation | 1.27 | 4.4 (copy of #24, 1.10) |
| #249 | close | styles of the same month of three years | 0.20 | 0.7 |
| #250 | close | control: the other months | 0.47 | 1.6 |
| #251 | close | the stock's own part in the same month of three years | -0.48 | -1.6 |

**What it means.** Persistence of styles beyond a day is not there: with #26 and #27 this is the third form that fails, and here the control is better than the idea. For a day, the larger moves carry it (1.27 against 1.10). The calendar of styles was luck of 2012-2017. Warning to myself: t of 2 to 3 in my own tables of style returns (#242, #249) turned into nothing twice; only t above 4 in both halves together (leverage) held.

**Neighbours of the dispersion condition** (`a13.py`, 7 ways to measure it, 5 alphas; Sharpe above / below the median of the past, 2012-17 | 2018-23): plain reversal #1 is 1.9 to 2.8 above against -1.0 to -0.1 below in the first half, 1.3 to 1.7 against -1.0 to -0.2 in the second, for every choice of window (10, 21, 42 days; 126, 252, 504 days) and for the quartile range in place of the deviation. #184 and #48 the same way (second half 1.3 to 2.0 above, -0.2 to 0.5 below). Volatility of the market instead of dispersion of own returns separates less. The state changes 7 to 13 times a year. For the cash surprise #133 it is not robust: it turns round with 42 days and with the quartile range in the first half. So that one is rather the reporting season. I take back what cycle 10 says on #133.

## Cycle 12: reversal by the state of the market, in the lab

| Test (close) | 10-day reversal of what 15 PCA factors leave, held | Sharpe | 2012-17 / 2018-23 | 2020-23 | Turnover | Net of 5 bps, best |
|---|---|---|---|---|---|---|
| #280 | always | 0.93 | 1.25 / 0.94 | 0.97 | 41% | 0.22 at 10 |
| #281 | dispersion above its median of the year | 1.04 | 1.92 / 0.95 | 1.17 | **23%** | 0.45 at 10 |
| #282 | control: dispersion below | **0.02** | -0.29 / 0.19 | -0.19 | 24% | |
| #283 | the market moved 3% or more in ten days | 0.97 | 1.73 / 0.97 | 1.02 | 30% | 0.32 at 10 |
| #284 | either of the two | 1.11 | 1.95 / 1.02 | 1.22 | 35% | 0.28 at 5 |
| #285 | 5 days: against the move with high dispersion, with it in calm | 1.17 | | 1.43 | | |

**What it means.** As expected (calm about 0), though "1.5 or more" was too high: 1.04, because the book is empty half of the time. All the P&L (2.9% a year) is made in half of the days with half of the trading. Exception: 2019, when high dispersion lost (-1.5) and calm earned (2.3). The idea came from stored P&L of the same years, so the lab's number confirms the code more than the idea.

**Three slow ones together** (stored P&L of #281, #197 and #151 at equal risk, not a test of the lab): 1.78, halves 3.04 / 1.36, every year positive (worst 0.4 in 2018, 0.8 in 2023). Leverage and reversal have a correlation of -0.18, both earn in stormy times; the short share earns in calm ones.

Look-ahead: #280 to #285 pass on the real data. For #281, #283 and #284 the check on made-up data was not possible, so their dates rest on the real-data check and on my reading of the code.

**Looks outside the lab**, for the count: about 16 x 23 pairs in `a3.py` at three horizons, 100 pairs in `a7.py`, 120 cells in `a11.py`, 7 neighbours in `a13.py`, 18 calendar marks in `a5.py`, 7 rules in `a10.py`.

**Next questions.** (1) The dispersion state as a weight between alphas of the whole library, not as a switch of one. (2) Late credit with real credit dates: days since a rating or debt event, debt due within a year. (3) Does the one-day forecast of styles help to choose the day of a trade at the close, where spreads are 3 bps?

# Second round

## Cycle 13: late credit, its own predictions

**The story, as a rule written before the tests.** When the market makes a large move, the debt of a company becomes safer or riskier, and the value of its equity should move at once by more than its beta says. Owners of single stocks take about ten days. If that is the reason, then
1. **Dose.** A threshold of 5% in place of 3% gives more per dollar traded. The ends of leverage (top and bottom fifth) give more per dollar than all stocks.
2. **Nearness.** *Among indebted companies*, those whose debt is due within a year, and those that hardly earn their interest or lose money, are late by more.
3. **Not any amplifier.** High fixed costs amplify the market's moves, too, but have nothing to do with credit: no lateness there. If they show it as well, the reason is "hidden betas", not credit.
4. **Attention.** More where few articles are written. (My doubt: the effect was largest in liquid stocks, which speaks against it.)
5. **Direction.** Both after falls and after rises, and after falls more (equity near default is an option). Read from stored P&L, no test.
New debt has no clear sign in this story (a company that just borrowed is safe for years, or it borrowed because it had to), so I don't test it.

**Would prove me wrong:** 2 and 3 both failing. State for all: direction of the last 10-day move of the equal-weighted market of 3% or more, held at most 10 days, as in #197. No other states are tried.

Coverage (`b1.py`, share of the universe): debt due in a year 0.33 (2012) to 0.48, interest and operating income 0.70 to 0.77, selling costs 0.43 to 0.47.

**Results** (own scorer, see the note before cycle 18; close; half-life 0 unless said).

| What | Sharpe | 2012-17 / 2018-23 | 2020-23 | Turnover | bps per dollar | Net of 3.5 bps |
|---|---|---|---|---|---|---|
| #197, 3%, held 10 days | 1.08 | 1.15 / 1.08 | 1.27 | 12% | 7.4 | 0.56 |
| 5%, held 10 days | 0.82 | 0.67 / 0.96 | 1.12 | 7% | 7.5 | 0.43 |
| 3%, only top and bottom fifth of leverage | 1.10 | 1.00 / 1.21 | 1.40 | 12% | 10.2 | 0.72 |
| among indebted: debt due within a year | **-0.45** | -0.10 / -0.69 | -0.25 | 12% | -2.3 | |
| among indebted: interest hardly earned | **0.11** | -0.14 / 0.24 | 0.28 | 13% | 1.0 | |
| among indebted: losses | **0.25** | 0.11 / 0.35 | 0.21 | 13% | 2.0 | |
| control: fixed costs in place of leverage | -0.12 | -0.38 / 0.01 | -0.06 | 12% | | |
| few articles / many articles | 0.86 / 0.90 | both halves positive | 0.77 / 1.29 | 16% | 5 | 0.23 / 0.28 |
| only while the move is 3% or more | **1.58** | 1.91 / 1.51 | 1.47 | 19% | 4.7 | 0.40 |
| the same, half-life 5 | 1.06 | 0.95 / 1.18 | 1.58 | 10% | 8.6 | 0.63 |
| only while it is 5% or more | 1.16 | 1.37 / 1.23 | 1.22 | 10% | 5.4 | 0.40 |
| **the same, half-life 5** | **1.13** | 1.08 / 1.24 | 1.41 | **6%** | **12.1** | **0.80** |

**What it means, by the story's own predictions.** Dose: half right (the ends of leverage give more per dollar, a higher threshold only with smoothing). **Nearness: wrong, all three.** Control: empty, as it should be. Attention: wrong. Direction: undecided. So the effect is real and it is about debt (cycle 6), but it is *not* about fear of default: among indebted companies the shaky ones are not later than the sound ones. I give up the sentence "debt gets safer and owners notice late". What is left is a fact without a proven reason: how much a company owes tells how its stock goes on after a large market move. In the best form the trade must be quick: one day later 0.95, five days later 0.54, three weeks later 0.26 (`b6.py`). Liquidity low/middle/high 0.95 / 0.48 / 0.94; long side 0.93, short side 0.63. The best 30 days make 60% of it. Half-life 5 is the best of five shown, so the net number is a little too good.

## Cycle 14: is every dependence followed late?

**Question.** Is lateness a matter of credit, or do stocks follow any large common move late that they depend on? **Rule before the tests, one for all:** a factor's last 10-day move is large when it is at least its own usual 10-day deviation (daily deviation of the past year times root 10); its direction is held at most 10 days; the score is the stock's dependence times this direction. Dependence is measured (252-day beta beside SPY), or a figure where there is one (leverage for credit). **Expected if general:** all six positive, 0.5 or more. **My guess:** only credit, as a stock's measured delay was noise in #86 and macro trends failed in #159.

(Cycle 13, direction and age, `b2.py`, stored P&L of #197.) After falls 1.45 bps a day, after rises 0.86 (2012-17: 0.86 and 1.00; 2018-23: 1.82 and 0.74; 2020-23: 2.10 and 1.04): more after falls only in the second half, so prediction 5 is neither confirmed nor refuted. Unexpected: nearly everything is earned on the days on which the ten-day move is **still** 3% or more (36% of the days: 2.4 bps, Sharpe 2.5; 2012-17 3.7, 2018-23 2.1, 2020-23 1.9). In the days after it has shrunk below 3% the book loses (-0.4). That is what the story should have said: when the market comes back, the reason to follow is gone. So I break my rule of "no other states" once, openly: no holding on, flat as soon as the move is below the threshold (3% and 5%).

**Results** (own scorer).

| Dependence times its last large move | Sharpe | 2012-17 / 2018-23 | 2020-23 | Turnover |
|---|---|---|---|---|
| oil, within industries / not neutral to them | 0.20 / 0.29 | 0.29 / 0.13; 0.38 / 0.20 | 0.17 / 0.19 | 13% |
| rates (TLT), within / not neutral | -0.33 / -0.21 | -0.69 / -0.23; -0.51 / -0.09 | -0.26 / -0.05 | 13% |
| leverage, move of HYG beyond SPY and TLT | 0.76 | 1.07 / 0.57 | 0.17 | 10% |
| own industry | 0.04 | 0.62 / -0.34 | -0.40 | 24% |

**What it means.** There is no family. Oil, rates and the own industry are followed at once. Only leverage is late, and it follows the whole market, not the part of credit that is its own (that part is 0.17 since 2020). I wrote that guess before.

## Cycle 15: people inside the company

**Question.** Nobody has tested insiders yet. Officers and directors who buy their own stock with their own money know it is cheap, and have few other reasons. Selling has many reasons. **On the other side:** investors who do not read Forms 4, or wait for numbers. **Rule before the tests:** window of 126 sessions (half a year, the time in which they may not sell again), officers and directors only, holders of 10% left out, number of people-days, not dollars; 0 for all others. **Expected:** buying 0.5 to 0.9 and stronger in the first month; selling outside of plans weaker (0.2 to 0.4); control (shares kept back for taxes, code F) nothing. **Wrong if** the control does as well or buying has nothing after styles (insiders buy what has fallen). Turnover should be about 2% to 8%.

**Results** (own scorer): officers' and directors' buying, half a year 0.27 (2020-23 0.05), last month 0.33 (0.41), in dollars 0.30 (0.14); selling, sold, -0.09; control (taxes) -0.32. Turnover 3% to 13%. **What it means:** nothing worth having in the 2,000 largest stocks after beta, volatility and size. The order is as expected, the size is a third of it. Not pursued: insiders buy in few and small companies.

## Cycle 16: who holds the stock (13F, from 2013)

**Question.** Do holdings of institutions say something, slowly? Three different reasons, each with its own sign, written before the tests: (a) *more holders*: when many funds open a position, good opinions are no longer locked out, positive (0.3 to 0.5); (b) *informed holders*: what hedge funds add, and what they hold among their ten largest positions, positive (0.5), stronger than (c) the control, what all institutions add; (d) *crowded*: shares in few hands, and holdings that are large against the daily volume, fall harder when somebody must sell: negative. **Wrong if** hedge funds say no more than all institutions. **Rule:** only reports known 48 days after the quarter's end, first reports only, held until the next quarter; turnover 1% to 4% by nature. Checked before (`b3.py`): reading a quarter takes half a second.

**Results** (own scorer; data from May 2013).

| What | Sharpe | 2012-17 / 2018-23 | 2020-23 | Turnover | bps per dollar | Net of 3.5 bps |
|---|---|---|---|---|---|---|
| more holders | 0.25 | 0.40 / 0.18 | 0.20 | 4% | 7 | 0.12 |
| **hedge funds added** | **0.89** | 1.17 / 0.71 | 0.81 | 4% | 11 | 0.60 |
| control: all institutions added | **-0.47** | -0.13 / -0.68 | -0.98 | 4% | | |
| among the ten largest of hedge funds | 0.52 | 0.30 / 0.67 | 0.57 | 3% | 16 | 0.41 |
| few hands, sold | 0.71 | 0.50 / 0.86 | 1.01 | 2% | 18 | 0.56 |
| days of volume to get out, sold | 0.11 | -0.49 / 0.45 | 0.72 | 4% | 2 | |

**What it means.** The story's own test holds: hedge funds and all institutions have *opposite* signs. Few hands is as expected, too. Days to get out is not stable. Goes on in cycle 19.

## Cycle 17: shorting and outside money, the slow forms

**Expected, before the tests.** #151 (short share of 21 days) should hold at 126 days with less turnover (0.7 to 1.0; if it dies, the edge was in the recent part). Shares not delivered (hard to borrow) sold: 0.5, mostly in the less liquid third. Outside money: companies that raise it do worse, debt and equity both 0.3 to 0.5, and the sum better than the parts. Wrong if only the payout side works, which the company researcher already has in #240 (buybacks).

**Results** (own scorer): short share of 126 days, sold: 1.02, as #151, at 4% turnover instead of 11% (table in cycle 18). Shares not delivered 0.42 (1.21 / -0.13; 2020-23 -0.30): gone. New debt -0.12, new shares 0.37 (2020-23 0.43), both 0.30: only new shares, which is the other side of #240's buybacks. Not pursued.

(**How these numbers were made.** The lab stood still from about 05:50: its workers ran out of memory and began again and again, so none of my waiting jobs was answered. I wrote a small scorer of my own (`score.py`, scratch folder) with the lab's steps: rank, neutral to industry, beta, volatility and size, smoothed, neutral again, close to close. It gives the lab's numbers for #197 (1.08; halves 1.15 and 1.08; turnover 12%), #79, #281 and #151. It has **no look-ahead check** and takes a flat 3.5 bps per dollar traded as cost. All ideas scored this way are in the lab's queue already, so they are counted as tries.)

## Cycle 18: what is the slow short share?

(Written after seeing in my own scorer that the share of 126 days keeps the whole Sharpe of the 21 days, 1.02, at 4% turnover.) **Question.** Is it knowledge of short sellers about the company, a bet on styles, or only the venue? The short file covers trades off the exchanges, so a high share could mean many things. **Expected if it is knowledge:** the own part, without 15 styles, is at least half as strong as the whole; shares short (from 2018) say the same, 0.4 or more; both together are better than each; the **control**, the share of all volume that is in the file at all, is empty. **Wrong if** only the style part works or the control does as well. Neighbour: 252 days.

(Cycle 18, results, own scorer.)

| What (sold) | Sharpe | 2012-17 / 2018-23 | 2020-23 | Turnover | bps per dollar | Net of 3.5 bps |
|---|---|---|---|---|---|---|
| short share, 126 days | **1.02** | 1.79 / 0.65 | 0.59 | 4% | 20 | **0.84** |
| neighbour: 252 days | 0.82 | 1.40 / 0.52 | 0.46 | 3% | 20 | 0.67 |
| own part, without 15 styles (half-life 10) | 0.86 | 1.49 / 0.60 | 0.52 | 2% | 23 | 0.73 |
| the part styles explain | 0.56 | 0.64 / 0.57 | 0.66 | 9% | 8 | 0.30 |
| control: share of volume that is in the file | -0.23 | -0.05 / -0.35 | -0.41 | 4% | | |
| shares short over shares outstanding (only 2018-23) | 0.02 | - / 0.02 | -0.09 | 3% | | |
| mean of both | 0.85 | 1.79 / 0.42 | 0.35 | 4% | 15 | 0.65 |

**What it means.** Knowledge rather than style: the own part keeps most of it, and the venue says nothing. But one prediction failed: the *amount* of shares short says nothing, so adding it only hurts. Amounts contain hedges and arbitrage (convertible bonds, mergers) that stay for years; the flow does not. That is an explanation after the fact. It is weaker since 2018, and 2018 and 2020 are below zero.

## Cycle 19: hedge funds against the others

(Written after cycle 16's numbers from my scorer, table there: what hedge funds add 0.89, what all institutions add -0.47.) **Question.** Is it what hedge funds know? **Checked first:** the kind of adviser is the one known at the time of the filing, no hindsight. **Expected:** the shift of a stock from others to hedge funds is at least as good as the added shares (0.9 or more); the number of hedge funds agrees (0.5); what the others add, sold, 0.4; the **control**, the same change one quarter older, half or less; over four quarters about 0.6. **Wrong if** the old change is as good as the fresh one (then it is a lasting trait of the stock, no news) or the number of funds says nothing. Last, one plain mean of ranks of the three things about owners that had a reason and worked (shift, few hands, short share): expected 1.3; it is chosen after seeing its parts.

(Cycle 19, results, own scorer; 13F data from May 2013 on, so the years before are empty.)

| What | Half-life 0 | Half-life 10 | 2012-17 / 2018-23 (0) | 2020-23 (0) | Turnover | bps per dollar | Net of 3.5 bps (0 / 10) |
|---|---|---|---|---|---|---|---|
| shift to hedge funds, one quarter | 0.95 | **1.10** | 1.20 / 0.83 | 1.03 | 4% | 12 | 0.67 / 0.85 |
| over four quarters | 1.01 | 0.92 | 1.10 / 1.01 | 1.29 | 3% | 18 | 0.82 / 0.75 |
| control: one quarter older | **0.83** | 0.57 | 0.22 / 1.26 | 1.36 | 3% | 11 | 0.55 / 0.32 |
| number of hedge funds | 0.37 | 0.54 | 0.99 / 0.00 | 0.02 | 4% | 5 | 0.10 / 0.30 |
| what the others add, sold | 0.85 | 0.79 | 0.75 / 0.96 | 1.25 | 4% | 14 | 0.63 / 0.61 |
| mean rank: shift, few hands, short share | **1.35** | 1.28 | 1.99 / 1.05 | 1.13 | **4%** | 21 | **1.12 / 1.12** |

**What it means.** The shift is real in both halves and since 2020. But the control is not empty: the old change still earns, mostly since 2018. Either the price needs half a year (then the four-quarter form is the natural one, and it is as good), or something lasting hides in it. The number of funds is weak: it is the size of the position that says something. "What the others add, sold" is half about new shares (P&L correlation 0.56 with companies that raised equity, which is known); the shift is not (0.20). **The mean of three** is the best slow book I have found: its parts correlate 0.10 to 0.42, it has nothing in common with #240 (0.02) or #79 (-0.11), a little with reversal #281 (0.37). It was chosen after seeing its parts.

## Cycle 20: which hedge funds, and is it their decision?

**Expected, before the test:** (1) funds with at most 50 stocks carry more than funds with more than 200 (0.8 against 0.4): who owns few has studied them; (2) the same filers in both quarters give as much as all (0.8 or more): otherwise it is the list of filers that changed; (3) without 15 styles at least two thirds stay; (4) **control**, advisers of mutual funds: zero or below. **Wrong if** the broad funds carry it (then it is a copy of what their models like) or (2) fails. 50 and 200 are round numbers, no others are tried.

(Cycle 20, results, own scorer.)

| Shift of the stock to | Half-life 0 | Half-life 10 | 2012-17 / 2018-23 (0) | 2020-23 (0) | Net of 3.5 bps (0 / 10) |
|---|---|---|---|---|---|
| hedge funds with at most 50 stocks | 0.76 | 0.96 | 0.30 / 1.09 | 0.94 | 0.49 / 0.70 |
| hedge funds with more than 200 | 0.46 | 0.73 | 0.88 / 0.25 | 0.40 | 0.19 / 0.47 |
| hedge funds that reported in both quarters | **1.03** | 1.11 | 1.48 / 0.77 | 0.99 | 0.74 / 0.85 |
| all hedge funds, without 15 styles | 0.99 | 1.09 | 1.31 / 0.83 | 1.02 | 0.58 / 0.81 |
| control: advisers of mutual funds | 0.11 | -0.28 | -0.14 / 0.28 | 0.33 | |

**What it means.** All four predictions hold over the whole time. The first one does not hold in 2012-17, where the broad funds were better, so I don't use the split.

**How robust is the mean of three** (`b6.py`, half-life 5: 1.29): one day later 1.26, five days later 1.26, 21 days later 1.12: no hurry, it can be traded with patient orders. Liquidity low/middle/high 1.25 / 1.03 / 1.03. Long side 1.14, short side 1.26. Worst fall 4.8%. It earns 2% a year on the gross book at low risk (1.6% a year), so it is a part of a book and needs size. The cost of borrowing is not in my numbers; the shorts are stocks that are sold short a lot.

**Together** (`cor.py`, sum of P&L at equal risk, 2014-2023, no new test): shift + short share + #240: 1.98 (2020-23 1.62). With the credit event (3%) and #281 as well: 2.64 (2018-23 2.25, 2020-23 2.37). All parts were chosen on the same years, so this is an upper limit.

**Own looks of the second round:** `b2.py` (4 periods x 6 states of one P&L), `cor.py` (one table, 3 sums), `b6.py` (two books, 9 cells each; run twice, the first time with wrong liquidity groups), five half-lives for each idea in the scorer. New ideas of this round: 50 (32 in cycles 13 to 17, 17 in cycles 18 to 20, one in cycle 21), all written down here.

**The lab's answers** (it was renewed at 07:25 and answered all waiting jobs): every number of my own scorer above is right to 0.02. New tests: cycle 13 #333, #335, #336, #338, #340, #342, #343, #345, #347, #348; cycle 14 #337, #339, #341, #344, #346, #350; cycle 15 #349, #351 to #354; cycle 16 #369, #371, #372, #374 to #376; cycle 17 #366 to #368, #370, #373; cycle 19 #377 to #379, #381, #383, #385; cycle 20 #380, #382, #384, #386, #387; cycle 18 in job 88. (Cycles 18 to 20 stand there as "unknown": I forgot to give my name.)

With the costs by time of the day, net of 5 bps a side at the best half-life, and for a book of $1M with modelled costs of the closing auction:

| Test | Gross | After styles | 2020-23 | Net of 5 bps | $1M |
|---|---|---|---|---|---|
| #327 (#79 again) | 1.56 | 1.82 | 1.40 | -0.21 at 0 | -0.55 |
| #329 (#197 again) | 1.08 | 1.38 | 1.27 | 0.25 at 0 | 0.17 |
| #348 credit, only while the move is 5% or more | 1.16 | 1.64 | 1.22 | **0.59 at 5** | 0.51 |
| #331 (#281 again) | 1.04 | 0.30 | 1.17 | 0.45 at 10 | 0.59 |
| #334 (#151 again) | 1.02 | 0.74 | 0.39 | 0.59 at 40 | 0.67 |
| #366 short share, 126 days | 1.02 | 0.75 | 0.59 | 0.65 at 5 | 0.73 |
| #377 shift to hedge funds | 0.95 | 1.04 | 1.03 | 0.62 at 20 | 0.72 |
| #378 over four quarters | 1.01 | 1.10 | 1.29 | 0.57 at 0 | 0.61 |
| #375 few hands | 0.70 | **-0.01** | 1.01 | 0.36 at 0 | 0.42 |
| **#385 mean of three** | **1.35** | 0.97 | 1.13 | **0.89 at 10** | **0.99** |

New here: **few hands is only a style** (own volatility, reversal). My reason for it (crowded owners) is not supported.

## Cycle 21: the slow book without the style

**Rule before the test:** the same mean of ranks without few hands: only the shift and the short share of 126 days, which both keep most of their Sharpe after styles. **Expected:** gross a little lower than #385 (1.25), after styles higher (1.1 or more). If after styles it is not better, few hands does no harm and #385 stays. One test.

| Test | Gross | 2012-17 / 2018-23 | 2020-23 | After styles | Turnover | Net of 5 bps | $1M |
|---|---|---|---|---|---|---|---|
| **#394 shift and short share** | **1.40** | 2.20 / 0.98 | 1.01 | **1.26** | 4% | **0.98 at 10** | **1.09** |

**What it means.** As expected, and better than #385 in every column but 2020-23 (1.01 against 1.13). I keep this one: two reasons, no style. By half-life 0 / 5 / 10 / 20 / 40: 1.40, 1.40, 1.41, 1.38, 1.28, a flat region. Weak points: the middle liquidity third gives almost nothing (0.11; low 1.21, high 0.79), for which I have no reason; 2018 and 2020 are about zero (0.3, -0.3); until May 2013 it is the short share alone; the second half is half of the first.

**Still open:** the lab's look-ahead check of all tests of this round (#327 to #394) was still waiting when I stopped; it takes some minutes for each alpha. The holdings are used from 48 days after the quarter's end and only when the filing was known by then.
