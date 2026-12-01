# Experiment 23 (Unit 3): Replacing NA Values with 3 & Renaming Multiple Columns

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To replace missing NA values with 3 and rename 'name' and 'score' columns in exam_data.

## R Source Code (`exp23.R`)
```r
ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily'), score=c(12.5,9,16.5,12,9), attempts=c(1,NA,2,NA,2), qualify=c('yes','no','yes','no','no'))
ex[is.na(ex)] <- 3; colnames(ex)[1:2] <- c('student_name', 'avg_score')
print(ex)
```

## Execution Output
```text
$ Rscript exp23.R
student_name avg_score attempts qualify
1    Anastasia      12.5        1     yes
2         Dima       9.0        3      no
3    Katherine      16.5        2     yes
4        James      12.0        3      no
5        Emily       9.0        2      no
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

