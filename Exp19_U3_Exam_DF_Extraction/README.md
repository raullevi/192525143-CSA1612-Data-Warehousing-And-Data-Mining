# Experiment 19 (Unit 3): Extracting Specific Columns, First 2 Rows & Subsets

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To extract name/score columns, first two rows, and 3rd/5th rows with 1st/3rd columns from exam_data.

## R Source Code (`exp19.R`)
```r
ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))
print(data.frame(ex$name, ex$score)); print(ex[1:2,]); print(ex[c(3,5), c(1,3)])
```

## Execution Output
```text
$ Rscript exp19.R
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
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

