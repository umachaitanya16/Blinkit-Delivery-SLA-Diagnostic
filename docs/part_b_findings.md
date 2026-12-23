# Part B findings

## (a) The three bottleneck patterns
The three worst cells are Andheri | Evening (on-time rate 8.2627%), Koramangala | Evening (30.5785%) and Whitefield | Lunch (51.4986%). The fourth-lowest cell, Powai | Evening, is at 70.1717%, which is 18.6731 points above the third (70.1717 - 51.4986). So the three are clearly separated from every other cell, and no other cell falls below 70%. Together they hold 1323 of the 8734 clean orders.

## (b) Lowest band, category and cluster
The lowest band is Evening (54.2256%), the lowest category is Fruits & Vegetables (62.8239%) and the lowest cluster is Andheri (64.9351%). A cluster average alone would have hidden the pattern: Andheri's average of 64.9351% looks like a moderate problem, but its Evening cell is at 8.2627% while its Afternoon, Morning and Lunch cells are all above 91%. The same happens in Whitefield, where the Lunch cell (51.4986%) is hidden inside a cluster average of 76.5722% and a Lunch band average of 84.6391%.

## (c) The boundary note
`on_time_pct` is 77.9025% when "within 10 minutes" is read as `<= 10`, and `on_time_pct_strict` is 65.0905% when it is read as `< 10`, a gap of 12.8120 points. The gap exists because 1119 orders took exactly 10 minutes: they count as on time under `<=` and as late under `<`. The wording of the promise therefore changes the headline KPI by almost 13 points, so the rule must be written down exactly as `<= 10` or `< 10`.

## (d) Test 1: bottleneck orders versus the rest
- H0: the mean delivery time of orders outside the three bottleneck cells is greater than or equal to that of orders inside them.
- H1: orders outside the three bottleneck cells are faster on average.
- Alpha: 0.05 (one-tailed Welch test).

The other orders average 8.1374 minutes and the bottleneck orders average 12.0907 minutes (t = -52.8482, df = 1676.2445, p < 0.0001). The decision is to reject H0.

A Type I error would mean concluding that the bottleneck cells are slower when they are not. Blinkit would then spend rider capacity and management attention on cells that were fine.

The p-value overstates the evidence because the three cells were chosen after looking at the data, precisely because they had the worst on-time rates. Comparing the worst three groups against everything else almost guarantees a gap, so the test is not a fair coin-toss comparison.

## (e) Test 2: Thane versus Powai (control)
- H0: the mean delivery time of Thane orders is greater than or equal to that of Powai orders.
- H1: Thane orders are faster on average.
- Alpha: 0.05.

Thane averages 8.2602 minutes and Powai 8.3104 (t = -0.6139, df = 2882.7790, p = 0.2697). The decision is to fail to reject H0.

Failing to reject H0 is not proof that Thane and Powai are equal. It only means this sample gave too little evidence of a difference; a small real gap (the observed gap is 0.0502 minutes) could exist and go undetected. A Type II error would mean concluding there is no difference when Thane really is faster, so Blinkit would miss a genuine advantage in Thane that could be learned from.

## (f) Where, not why
The cell table shows where the promise breaks but not why, because a pattern in the data is a correlation and not a demonstrated cause. A possible lurking variable is riders available per open order (`riders_per_open_order`), which may be lower in the evening and may be what actually slows those orders; cause unknown until Part C tests it.