# Experiment 14 (Unit 2): Temperature Conversion Functions & Recursive Binary Converter

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To implement Fahrenheit/Kelvin/Celsius functions and recursive decimal-to-binary conversion.

## R Source Code (`exp14.R`)
```r
k2c <- function(t) t - 273.15; f2k <- function(t) (t - 32)*(5/9) + 273.15; f2c <- function(t) k2c(f2k(t))
cat('100F =', f2c(100), 'C\n')
to_bin <- function(n) { if (n > 1) to_bin(as.integer(n/2)); cat(n %% 2) }
cat('52 in binary = '); to_bin(52); cat('\n')
```

## Execution Output
```text
$ Rscript exp14.R
100F = 37.77778 C
52 in binary = 110100
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

