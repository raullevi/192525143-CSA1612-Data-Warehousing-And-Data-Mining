# Experiment 30 (Unit 4): Skewness, Kurtosis & Histogram of Commute Travel Time

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To analyze travel time distribution using skewness, kurtosis, and a histogram plot.

## R Source Code (`exp30.R`)
```r
t <- c(46.45,34.34,30,56,12,44.67,43,36.45,48,35.67,37.23,32.7,39.20,40.01,45.02,34.12,33.19)
cat('Skewness =', mean((t-mean(t))^3)/sd(t)^3, '| Kurtosis =', mean((t-mean(t))^4)/sd(t)^4 - 3, '\n')
png('travel_hist.png', width=650, height=500); hist(t, col='steelblue', main='Travel Time Histogram', xlab='Time (min)'); dev.off()
```

## Execution Output
```text
$ Rscript exp30.R
Skewness = -0.7371395 | Kurtosis = 1.262199 
null device 
          1
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](travel_hist.png)
