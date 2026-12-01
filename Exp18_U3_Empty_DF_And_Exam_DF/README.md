# Experiment 18 (Unit 3): Empty Data Frame & Exam Data Frame from Four Vectors

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To create an empty typed data frame and construct exam_data from four vectors.

## R Source Code (`exp18.R`)
```r
str(data.frame(Ints=integer(), Doubles=double(), Chars=character(), Logicals=logical(), Factors=factor()))
ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))
print(ex)
```

## Execution Output
```text
$ Rscript exp18.R
'data.frame':	0 obs. of  5 variables:
 $ Ints    : int 
 $ Doubles : num 
 $ Chars   : chr 
 $ Logicals: logi 
 $ Factors : Factor w/ 0 levels: 
        name score attempts qualify
1  Anastasia  12.5        1     yes
2       Dima   9.0        3      no
3  Katherine  16.5        2     yes
4      James  12.0        3      no
5      Emily   9.0        2      no
6    Michael  20.0        3     yes
7    Matthew  14.5        1     yes
8      Laura  13.5        1      no
9      Kevin   8.0        2      no
10     Jonas  19.0        1     yes
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

