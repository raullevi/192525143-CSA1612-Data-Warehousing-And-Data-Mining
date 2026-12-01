# Experiment 10 (Unit 2): For-If Filtering on mtcars$disp & Nested If-Else Vowel Index

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To filter mtcars$disp >= 160 with next/break and evaluate nested if-else vowel indexing.

## R Source Code (`exp10.R`)
```r
for (i in mtcars$disp) { if (i < 160) next; print(i) }
for (i in mtcars$disp) { if (i < 160) break; print(i) }
v <- function(z) if (z=='a') 1 else if (z=='e') 2 else if (z=='i') 3 else if (z=='o') 4 else 5
cat('z=i ->', v('i'), '| z=u ->', v('u'), '\n')
```

## Execution Output
```text
$ Rscript exp10.R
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
z=i -> 3 | z=u -> 5
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

