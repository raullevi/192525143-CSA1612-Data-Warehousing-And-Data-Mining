# Experiment 11 (Unit 3): Empty Data Frame, Exam Data Slicing, Dropping & Multi-Column Sorting

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To create an empty data frame, build exam_data from vectors, slice, add/drop rows and columns, and sort by multiple columns.

## R Source Code (`exp11.R`)
```r
str(data.frame(Ints=integer(), Doubles=double(), Chars=character(), Logicals=logical(), Factors=factor()))
ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))
print(data.frame(ex$name, ex$score)); print(ex[1:2,]); print(ex[c(3,5), c(1,3)])
ex$country <- 'USA'; ex <- rbind(ex, data.frame(name=c('Robert','Sophia'), score=c(10.5,9), attempts=c(1,3), qualify=c('yes','no'), country='USA'))
print(subset(ex, select=-c(name, qualify))[1:5,]); print(ex[-c(2,4,6),][with(ex[-c(2,4,6),], order(name, score)),])
```

## Execution Output
```text
$ Rscript exp11.R
'data.frame':	0 obs. of  5 variables:
 $ Ints    : int 
 $ Doubles : num 
 $ Chars   : chr 
 $ Logicals: logi 
 $ Factors : Factor w/ 0 levels: 
     ex.name ex.score
1  Anastasia     12.5
2       Dima      9.0
3  Katherine     16.5
4      James     12.0
5      Emily      9.0
6    Michael     20.0
7    Matthew     14.5
8      Laura     13.5
9      Kevin      8.0
10     Jonas     19.0
       name score attempts qualify
1 Anastasia  12.5        1     yes
2      Dima   9.0        3      no
       name attempts
3 Katherine        2
5     Emily        2
  score attempts country
1  12.5        1     USA
2   9.0        3     USA
3  16.5        2     USA
4  12.0        3     USA
5   9.0        2     USA
        name score attempts qualify country
1  Anastasia  12.5        1     yes     USA
5      Emily   9.0        2      no     USA
10     Jonas  19.0        1     yes     USA
3  Katherine  16.5        2     yes     USA
9      Kevin   8.0        2      no     USA
8      Laura  13.5        1      no     USA
7    Matthew  14.5        1     yes     USA
11    Robert  10.5        1     yes     USA
12    Sophia   9.0        3      no     USA
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

