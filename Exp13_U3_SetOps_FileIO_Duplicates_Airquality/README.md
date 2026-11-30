# Experiment 13 (Unit 3): Set Operations, File I/O, Duplicate Detection & Airquality Dataset

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To apply setdiff/intersect/union, save and inspect .rda files, count NAs, find unique rows, and manipulate the airquality dataset.

## R Source Code (`exp13.R`)
```r
a <- c('a','b','c','d','e'); b <- c('d','e','f','g')
print(setdiff(a,b)); print(intersect(a,b)); print(union(a,b))
save(a, file='data.rda'); print(file.info('data.rda')[,c('size','isdir')])
ab <- data.frame(a=c(10,20,10,10,40,50,20,30), b=c(10,30,10,20,0,50,30,30))
print(duplicated(ab)); print(unique(ab))
aq <- airquality; aq[,c('Solar.R','Wind')] <- NULL; print(head(aq[order(aq[,1]),], 6))
```

## Execution Output
```text
$ Rscript exp13.R
[1] "a" "b" "c"
[1] "d" "e"
[1] "a" "b" "c" "d" "e" "f" "g"
         size isdir
data.rda   80 FALSE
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

