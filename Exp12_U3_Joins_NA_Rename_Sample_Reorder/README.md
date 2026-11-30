# Experiment 12 (Unit 3): Data Frame Joins, NA Replacement, Column Renaming & Sampling

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To perform Left, Right, Full Outer, and Cross joins, replace NA values, rename columns, sample random rows, and reorder columns.

## R Source Code (`exp12.R`)
```r
df1 <- data.frame(numid=c(12,14,10,11)); df2 <- data.frame(numid=c(13,15,11,12))
print(merge(df1, df2, by='numid', all.x=T)); print(merge(df1, df2, by='numid', all.y=T))
print(merge(df1, df2, by='numid', all=T)); print(merge(df1, df2, by=NULL))
ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily'), score=c(12.5,9,16.5,12,9), attempts=c(1,NA,2,NA,2), qualify=c('yes','no','yes','no','no'))
ex[is.na(ex)] <- 3; colnames(ex)[1:2] <- c('student_name','avg_score'); set.seed(1)
print(ex[sample(nrow(ex), 3), c('student_name','attempts','avg_score','qualify')])
```

## Execution Output
```text
$ Rscript exp12.R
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
  student_name attempts avg_score qualify
1    Anastasia        1      12.5     yes
4        James        3      12.0      no
3    Katherine        2      16.5     yes
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

