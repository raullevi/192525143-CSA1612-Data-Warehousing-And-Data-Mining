# Experiment 02 (Unit 1): List Creation & 2x2 Matrix Algebra

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To create a numeric list and compute 2*x, y*y, t(y), and x %*% y on 2x2 matrices.

## R Source Code (`exp02.R`)
```r
print(list(c(10, 20, 30, 40)))
x <- matrix(c(3, 2, 4, 5), 2, 2); y <- matrix(c(6, 7, 5, 4), 2, 2)
print(2 * x); print(y * y); print(t(y)); print(x %*% y)
```

## Execution Output
```text
$ Rscript exp02.R
[[1]]
[1] 10 20 30 40

     [,1] [,2]
[1,]    6    8
[2,]    4   10
     [,1] [,2]
[1,]   36   25
[2,]   49   16
     [,1] [,2]
[1,]    6    7
[2,]    5    4
     [,1] [,2]
[1,]   46   31
[2,]   47   30
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

