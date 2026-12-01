# Experiment 08 (Unit 2): While Loop (Skip 7) & Repeat Loop (10 Iterations)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To print numbers up to 35 skipping 7 using while, and repeat 3 random numbers 10 times using repeat.

## R Source Code (`exp08.R`)
```r
x <- 0; while (x < 35) { x <- x + 1; if (x == 7) next; if (x <= 12) print(x) }
set.seed(23); r <- rnorm(3); k <- 1; repeat { print(r); k <- k + 1; if (k > 10) break }
```

## Execution Output
```text
$ Rscript exp08.R
[1] 1
[1] 2
[1] 3
[1] 4
[1] 5
[1] 6
[1] 8
[1] 9
[1] 10
[1] 11
[1] 12
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
[1]  0.1932123 -0.4346821  0.9132671
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

