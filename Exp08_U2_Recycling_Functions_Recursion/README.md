# Experiment 08 (Unit 2): Vector Recycling, Temperature Functions & Recursive Binary Conversion

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To demonstrate R vector recycling rules, temperature conversion functions, and recursive decimal-to-binary conversion.

## R Source Code (`exp08.R`)
```r
suppressWarnings({ print(c(3,5,6,8)+c(3,3,3)); print(c(1:6)+c(1,3)); print(c(1:5)+c(1,3)); print(c(1,2,3)*c(0,3,6)); print(c(1,3,5)*c(2,4)) })
k2c <- function(t) t - 273.15; f2k <- function(t) (t - 32)*(5/9) + 273.15; f2c <- function(t) k2c(f2k(t))
cat('100F in C =', f2c(100), '\n')
to_bin <- function(n) { if (n > 1) to_bin(as.integer(n/2)); cat(n %% 2) }
cat('Binary of 52: '); to_bin(52); cat('\n')
```

## Execution Output
```text
$ Rscript exp08.R
[1]  6  8  9 11
[1] 2 5 4 7 6 9
[1] 2 5 4 7 6
[1]  0  6 18
[1]  2 12 10
100F in C = 37.77778 
Binary of 52: 110100
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

