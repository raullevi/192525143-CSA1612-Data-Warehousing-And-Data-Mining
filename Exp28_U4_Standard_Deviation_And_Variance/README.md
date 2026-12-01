# Experiment 28 (Unit 4): Standard Deviation & Variance of Age and %Fat

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To compute sample standard deviation and variance for the 18-adult age and body-fat dataset.

## R Source Code (`exp28.R`)
```r
age <- c(23,23,27,27,39,41,47,49,50,52,54,54,56,57,58,58,60,61)
fat <- c(9.5,26.5,7.8,17.8,31.4,25.9,27.4,27.2,31.2,34.6,42.5,28.8,33.4,30.2,34.1,32.9,41.2,35.7)
cat('SD(age)=', sd(age), '| SD(fat)=', sd(fat), '\n')
cat('Var(age)=', var(age), '| Var(fat)=', var(fat), '\n')
```

## Execution Output
```text
$ Rscript exp28.R
SD(age)= 13.21862 | SD(fat)= 9.254395 
Var(age)= 174.732 | Var(fat)= 85.64382
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

