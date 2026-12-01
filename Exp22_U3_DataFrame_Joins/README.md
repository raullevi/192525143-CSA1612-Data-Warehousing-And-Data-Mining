# Experiment 22 (Unit 3): Left, Right, Full Outer & Cross Joins on Data Frames

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To perform Left, Right, Full Outer, and Cross joins between two data frames using merge().

## R Source Code (`exp22.R`)
```r
df1 <- data.frame(numid=c(12,14,10,11)); df2 <- data.frame(numid=c(13,15,11,12))
print(merge(df1, df2, by='numid', all.x=TRUE)); print(merge(df1, df2, by='numid', all.y=TRUE))
print(merge(df1, df2, by='numid', all=TRUE)); print(merge(df1, df2, by=NULL))
```

## Execution Output
```text
$ Rscript exp22.R
numid
1    10
2    11
3    12
4    14
  numid
1    11
2    12
3    13
4    15
  numid
1    10
2    11
3    12
4    13
5    14
6    15
   numid.x numid.y
1       12      13
2       14      13
3       10      13
4       11      13
5       12      15
6       14      15
7       10      15
8       11      15
9       12      11
10      14      11
11      10      11
12      11      11
13      12      12
14      14      12
15      10      12
16      11      12
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

