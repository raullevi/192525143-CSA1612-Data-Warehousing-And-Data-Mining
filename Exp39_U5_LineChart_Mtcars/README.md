# Experiment 39 (Unit 5): Multiple Line Chart (mpg vs qsec in mtcars)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To plot multiple lines (mpg and qsec) on a single chart using plot() and lines().

## R Source Code (`exp39.R`)
```r
png('line_chart_mtcars.png', width=650, height=500)
plot(mtcars$mpg, type='o', col='red', xlab='Car Index', ylab='Value', main='Line Chart: mpg vs qsec', ylim=c(10,36))
lines(mtcars$qsec, type='o', col='green'); legend('topright', c('mpg','qsec'), col=c('red','green'), lty=1, pch=1)
dev.off(); cat('Generated line_chart_mtcars.png\n')
```

## Execution Output
```text
$ Rscript exp39.R
null device 
          1 
Generated line_chart_mtcars.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](line_chart_mtcars.png)
