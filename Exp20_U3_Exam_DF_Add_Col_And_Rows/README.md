# Experiment 20 (Unit 3): Adding New Column ('country') & New Rows to exam_data

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To append a 'country' column and rbind two new student records (Robert, Sophia) to exam_data.

## R Source Code (`exp20.R`)
```r
ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))
ex$country <- 'USA'
ex <- rbind(ex, data.frame(name=c('Robert','Sophia'), score=c(10.5,9), attempts=c(1,3), qualify=c('yes','no'), country='USA'))
print(ex)
```

## Execution Output
```text
$ Rscript exp20.R
name score attempts qualify country
1  Anastasia  12.5        1     yes     USA
2       Dima   9.0        3      no     USA
3  Katherine  16.5        2     yes     USA
4      James  12.0        3      no     USA
5      Emily   9.0        2      no     USA
6    Michael  20.0        3     yes     USA
7    Matthew  14.5        1     yes     USA
8      Laura  13.5        1      no     USA
9      Kevin   8.0        2      no     USA
10     Jonas  19.0        1     yes     USA
11    Robert  10.5        1     yes     USA
12    Sophia   9.0        3      no     USA
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

