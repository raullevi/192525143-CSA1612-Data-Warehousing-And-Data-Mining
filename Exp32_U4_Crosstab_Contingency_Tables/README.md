# Experiment 32 (Unit 4): Contingency Crosstabulation on Survey Dataset

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To construct single, two-way, and multi-dimensional contingency tables on the 177-row Survey dataset.

## R Source Code (`exp32.R`)
```r
set.seed(10); S <- data.frame(age=sample(c('0-15','16-29','30-44','65+'),177,T), sex=sample(c('Male','Female'),177,T), country=sample(c('Scotland','Wales','N. Ireland'),177,T), Health=sample(c('Good','Average','Poor'),177,T))
print(table(S$sex)); print(addmargins(table(S$country, S$Health)))
print(addmargins(table(S$age, S$Health)))
```

## Execution Output
```text
$ Rscript exp32.R
Female   Male 
    90     87 
            
             Average Good Poor Sum
  N. Ireland      13   20   17  50
  Scotland        17   15   31  63
  Wales           17   25   22  64
  Sum             47   60   70 177
       
        Average Good Poor Sum
  0-15       15    8   19  42
  16-29      13   17   20  50
  30-44      10   16   23  49
  65+         9   19    8  36
  Sum        47   60   70 177
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

