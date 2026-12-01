# Experiment 26 (Unit 3): Counting NAs, Unique/Duplicated Rows & Airquality Dataset

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To count NA values, detect duplicates/unique rows, and sort/drop columns in airquality.

## R Source Code (`exp26.R`)
```r
cat('NA count =', sum(is.na(c(1, NA, 2, NA, 2, NA, 1, NA, 2, 1))), '\n')
ab <- data.frame(a=c(10,20,10,10,40,50,20,30), b=c(10,30,10,20,0,50,30,30))
print(duplicated(ab)); print(unique(ab))
aq <- airquality; aq[, c('Solar.R','Wind')] <- NULL; print(head(aq[order(aq[,1]),], 6))
```

## Execution Output
```text
$ Rscript exp26.R
NA count = 4 
[1] FALSE FALSE  TRUE FALSE FALSE FALSE  TRUE FALSE
   a  b
1 10 10
2 20 30
4 10 20
5 40  0
6 50 50
8 30 30
    Ozone Temp Month Day
21      1   59     5  21
23      4   61     5  23
18      6   57     5  18
11      7   74     5  11
76      7   80     7  15
147     7   69     9  24
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

