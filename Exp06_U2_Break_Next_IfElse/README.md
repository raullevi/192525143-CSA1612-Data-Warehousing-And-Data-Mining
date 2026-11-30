# Experiment 06 (Unit 2): Break, Next, Mtcars Filtering & Nested If-Else Statements

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To demonstrate break/next in random normal loops, filter mtcars$disp values, and evaluate nested if-else vowel indexing.

## R Source Code (`exp06.R`)
```r
set.seed(3); while (TRUE) { x <- rnorm(1); print(x); if (x > 1) break }
set.seed(3); while (TRUE) { x <- rnorm(1); if (x < 0) next; print(x); if (x > 1) break }
for (i in mtcars$disp) { if (i < 160) next; print(i) }
for (i in mtcars$disp) { if (i < 160) break; print(i) }
vowel_idx <- function(z) if (z=='a') 1 else if (z=='e') 2 else if (z=='i') 3 else if (z=='o') 4 else 5
print(vowel_idx('i')); print(vowel_idx('u'))
```

## Execution Output
```text
$ Rscript exp06.R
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
[1] 160
[1] 160
[1] 258
[1] 360
[1] 225
[1] 360
[1] 167.6
[1] 167.6
[1] 275.8
[1] 275.8
[1] 275.8
[1] 472
[1] 460
[1] 440
[1] 318
[1] 304
[1] 350
[1] 400
[1] 351
[1] 301
[1] 160
[1] 160
[1] 3
[1] 5
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

