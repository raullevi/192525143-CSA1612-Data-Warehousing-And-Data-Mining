# Experiment 13 (Unit 2): Vector Recycling Rules in Arithmetic Operations

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To demonstrate R vector recycling behavior with equal-multiple and non-multiple vector lengths.

## R Source Code (`exp13.R`)
```r
suppressWarnings({
  print(c(3,5,6,8) + c(3,3,3)); print(c(1,2,3,4,5,6) + c(1,3))
  print(c(1,2,3,4,5) + c(1,3)); print(c(1,2,3) * c(0,3,6)); print(c(1,3,5) * c(2,4))
})
```

## Execution Output
```text
$ Rscript exp13.R
[1]  6  8  9 11
[1] 2 5 4 7 6 9
[1] 2 5 4 7 6
[1]  0  6 18
[1]  2 12 10
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

