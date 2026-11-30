# Experiment 16 (Unit 4): Contingency Crosstabulation, Covariance & Correlation Matrix

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To generate multi-dimensional contingency tables and compute covariance and correlation matrices for preference data.

## R Source Code (`exp16.R`)
```r
set.seed(10); Survey <- data.frame(age=sample(c('0-15','16-29','30-44','65+'),177,T), sex=sample(c('Male','Female'),177,T), country=sample(c('Scotland','Wales','N. Ireland'),177,T), Health=sample(c('Good','Average','Poor'),177,T))
print(addmargins(table(Survey$country, Survey$Health)))
print(addmargins(table(Survey$age, Survey$Health)))
ph <- data.frame(A=c(18,2,20), B=c(22,28,10), C=c(20,40,40))
cat('cov(B,C)=', cov(ph$B, ph$C), 'cor(B,C)=', cor(ph$B, ph$C), '\n')
print(cov(ph)); print(cor(ph))
```

## Execution Output
```text
$ Rscript exp16.R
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
cov(B,C)= -20 cor(B,C)= -0.1889822 
          A   B         C
A  97.33333 -74 -46.66667
B -74.00000  84 -20.00000
C -46.66667 -20 133.33333
           A          B          C
A  1.0000000 -0.8183918 -0.4096440
B -0.8183918  1.0000000 -0.1889822
C -0.4096440 -0.1889822  1.0000000
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

