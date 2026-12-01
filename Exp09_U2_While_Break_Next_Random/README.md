# Experiment 09 (Unit 2): Break & Next Statements in Random Normal While Loops

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To break a while loop when rnorm(1) > 1 and skip negative numbers using next.

## R Source Code (`exp09.R`)
```r
set.seed(3); while (TRUE) { x <- rnorm(1); print(x); if (x > 1) break }
set.seed(3); while (TRUE) { x <- rnorm(1); if (x < 0) next; print(x); if (x > 1) break }
```

## Execution Output
```text
$ Rscript exp09.R
[1] -0.9619334
[1] -0.2925257
[1] 0.2587882
[1] -1.152132
[1] 0.1957828
[1] 0.03012394
[1] 0.08541773
[1] 1.11661
[1] 0.2587882
[1] 0.1957828
[1] 0.03012394
[1] 0.08541773
[1] 1.11661
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

