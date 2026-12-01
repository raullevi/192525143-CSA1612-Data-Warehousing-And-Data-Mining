# Experiment 21 (Unit 3): Dropping Columns/Rows & Multi-Column Sorting

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To drop columns by name, drop rows by index, and sort exam_data by name and score.

## R Source Code (`exp21.R`)
```r
ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))
print(subset(ex, select=-c(name, qualify))[1:5,])
print(ex[-c(2,4,6),][with(ex[-c(2,4,6),], order(name, score)),])
```

## Execution Output
```text
$ Rscript exp21.R
score attempts
1  12.5        1
2   9.0        3
3  16.5        2
4  12.0        3
5   9.0        2
        name score attempts qualify
1  Anastasia  12.5        1     yes
5      Emily   9.0        2      no
10     Jonas  19.0        1     yes
3  Katherine  16.5        2     yes
9      Kevin   8.0        2      no
8      Laura  13.5        1      no
7    Matthew  14.5        1     yes
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

