# Experiment 15 (Unit 4): Quartiles, IQR, Skewness, Kurtosis & Distribution Histograms

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To calculate Q1, Q3, and IQR for age data, and compute skewness, kurtosis, and histograms for travel time and normal samples.

## R Source Code (`exp15.R`)
```r
age <- c(13,15,16,16,19,20,20,21,22,22,25,25,25,25,30,33,33,35,35,35,35,36,40,45,46,52,70)
print(quantile(age, c(0.25, 0.75))); cat('IQR =', IQR(age), '\n')
skew <- function(x) mean((x-mean(x))^3)/sd(x)^3; kurt <- function(x) mean((x-mean(x))^4)/sd(x)^4 - 3
t <- c(46.45,34.34,30,56,12,44.67,43,36.45,48,35.67,37.23,32.7,39.20,40.01,45.02,34.12,33.19)
cat('Travel Skew=', skew(t), 'Kurt=', kurt(t), '\n')
set.seed(42); s <- rnorm(5000, 70, 7.2); cat('Normal Skew=', skew(s), 'Kurt=', kurt(s), '\n')
png('exp15_norm_hist.png'); hist(s, freq=F, col='tomato', main='Normal Sample (n=5000, mu=70, sd=7.2)', xlab='Value'); dev.off()
```

## Execution Output
```text
$ Rscript exp15.R
25%  75% 
20.5 35.0 
IQR = 14.5 
Travel Skew= -0.7371395 Kurt= 1.262199 
Normal Skew= -0.01767612 Kurt= 0.01319949 
null device 
          1
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](exp15_norm_hist.png)
