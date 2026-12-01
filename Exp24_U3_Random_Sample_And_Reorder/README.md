# Experiment 24 (Unit 3): Random Row Sampling & Reordering Data Frame Columns

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To select 3 random rows using sample() and reorder columns by name.

## R Source Code (`exp24.R`)
```r
ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))
set.seed(1); print(ex[sample(nrow(ex), 3),])
print(head(ex[c('name','attempts','score','qualify')], 5))
```

## Execution Output
```text
$ Rscript exp24.R
name score attempts qualify
9   Kevin   8.0        2      no
4   James  12.0        3      no
7 Matthew  14.5        1     yes
       name attempts score qualify
1 Anastasia        1  12.5     yes
2      Dima        3   9.0      no
3 Katherine        2  16.5     yes
4     James        3  12.0      no
5     Emily        2   9.0      no
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

