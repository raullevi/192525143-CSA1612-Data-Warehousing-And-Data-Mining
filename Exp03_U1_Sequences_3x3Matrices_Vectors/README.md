# Experiment 03 (Unit 1): Sequences, 3x3 Matrix Operations & Vector-to-Array Construction

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To generate sequences using seq() and rep(), perform 3x3 matrix operations, and combine vectors into a named 3D array.

## R Source Code (`exp03.R`)
```r
print(7:11); print(seq(2, 9)); print(seq(6, -4, by=-2)); print(rep(2, 4)); print(rep(c(1, 2), 4))
x <- matrix(1:9, 3, 3); y <- matrix(9:1, 3, 3)
print(2 * x); print(y * y); print(t(y)); print(x %*% y)
v1 <- c(8, 9, 1); v2 <- c(20, 21, 22, 23, 24, 25)
res <- array(c(v1, v2), dim=c(3,3,2), dimnames=list(c('R1','R2','R3'), c('C1','C2','C3'), c('M1','M2')))
print(res)
```

## Execution Output
```text
$ Rscript exp03.R
[1]  7  8  9 10 11
[1] 2 3 4 5 6 7 8 9
[1]  6  4  2  0 -2 -4
[1] 2 2 2 2
[1] 1 2 1 2 1 2 1 2
     [,1] [,2] [,3]
[1,]    2    8   14
[2,]    4   10   16
[3,]    6   12   18
     [,1] [,2] [,3]
[1,]   81   36    9
[2,]   64   25    4
[3,]   49   16    1
     [,1] [,2] [,3]
[1,]    9    8    7
[2,]    6    5    4
[3,]    3    2    1
     [,1] [,2] [,3]
[1,]   90   54   18
[2,]  114   69   24
[3,]  138   84   30
, , M1

   C1 C2 C3
R1  8 20 23
R2  9 21 24
R3  1 22 25

, , M2

   C1 C2 C3
R1  8 20 23
R2  9 21 24
R3  1 22 25
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

