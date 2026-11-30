# Experiment 05 (Unit 2): Control Loops: For, While (with Skip) & Repeat Loops

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To implement for loops (cubes & iris column lengths), while loop skipping 7, and repeat loop with fixed repetitions.

## R Source Code (`exp05.R`)
```r
for (i in 1:7) print(i^3)
for (n in names(iris)) print(paste0(n, ' (', nchar(n), ')'))
x <- 0; while (x < 35) { x <- x + 1; if (x == 7) next; if (x <= 12) print(x) }
set.seed(23); r <- rnorm(3); k <- 1; repeat { print(r); k <- k + 1; if (k > 10) break }
```

## Execution Output
```text
$ Rscript exp05.R
[1] 1
[1] 8
[1] 27
[1] 64
[1] 125
[1] 216
[1] 343
[1] "Sepal.Length (12)"
[1] "Sepal.Width (11)"
[1] "Petal.Length (12)"
[1] "Petal.Width (11)"
[1] "Species (7)"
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

