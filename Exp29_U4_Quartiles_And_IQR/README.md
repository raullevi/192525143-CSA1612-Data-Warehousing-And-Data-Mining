# Experiment 29 (Unit 4): Dispersion Metrics: Quartiles (Q1, Q3) & Interquartile Range

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To compute Q1, Q3, and IQR for the sorted age distribution.

## R Source Code (`exp29.R`)
```r
age <- c(13,15,16,16,19,20,20,21,22,22,25,25,25,25,30,33,33,35,35,35,35,36,40,45,46,52,70)
print(quantile(age, c(0.25, 0.75)))
cat('IQR =', IQR(age), '\n')
```

## Execution Output
```text
$ Rscript exp29.R
25%  75% 
20.5 35.0 
IQR = 14.5
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

