# Experiment 31 (Unit 4): Normal Distribution (n=5000) Skewness, Kurtosis & Density Plot

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To generate 5000 normal variates (mean=70, sd=7.2), compute skewness/kurtosis, and plot density histogram.

## R Source Code (`exp31.R`)
```r
set.seed(42); s <- rnorm(5000, mean=70, sd=7.2)
cat('Skewness =', mean((s-mean(s))^3)/sd(s)^3, '| Kurtosis =', mean((s-mean(s))^4)/sd(s)^4 - 3, '\n')
png('normal_hist.png', width=650, height=500); hist(s, freq=FALSE, col='tomato', main='Normal Sample (n=5000, mu=70, sd=7.2)', xlab='Value'); dev.off()
```

## Execution Output
```text
$ Rscript exp31.R
Skewness = -0.01767612 | Kurtosis = 0.01319949 
null device 
          1
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](normal_hist.png)
