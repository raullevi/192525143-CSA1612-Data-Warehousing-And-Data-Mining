# Experiment 21 (Unit 5): Multiple Line Chart Comparison (mpg vs qsec in mtcars)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To plot multiple trend lines (mpg and qsec) on a single chart using plot() and lines().

## R Source Code (`exp21.R`)
```r
png('line_chart_mtcars.png', width=700, height=550)
plot(mtcars$mpg, type='o', col='red', xlab='Car Index', ylab='Value', main='Line Chart: mpg vs qsec (mtcars)', ylim=c(10,36))
lines(mtcars$qsec, type='o', col='green')
legend('topright', legend=c('mpg','qsec'), col=c('red','green'), lty=1, pch=1)
dev.off(); cat('Generated line_chart_mtcars.png\n')
```

## Execution Output
```text
$ Rscript exp21.R
null device 
          1 
Generated line_chart_mtcars.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](line_chart_mtcars.png)
