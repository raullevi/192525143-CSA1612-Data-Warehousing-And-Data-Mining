# Experiment 19 (Unit 5): Custom-Binned Histogram of AirPassengers Dataset

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To plot a histogram for AirPassengers starting at 100 on the x-axis with 150-wide bins from 200 to 700.

## R Source Code (`exp19.R`)
```r
png('histogram_airpassengers.png', width=700, height=550)
hist(AirPassengers, main='Histogram for Air Passengers', xlab='Passengers', border='blue', col='green', las=1, breaks=c(100, seq(200, 700, 150)))
dev.off(); cat('Generated histogram_airpassengers.png\n')
```

## Execution Output
```text
$ Rscript exp19.R
null device 
          1 
Generated histogram_airpassengers.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](histogram_airpassengers.png)
