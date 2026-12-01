# Experiment 38 (Unit 5): Pie Chart for Political Knowledge Dataset

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To generate a labeled color pie chart for the Political Knowledge dataset.

## R Source Code (`exp38.R`)
```r
pk <- data.frame(country=c('Denmark','Finland','UK','US'), score=c(32,27,25,16)); print(pk)
png('pie_chart.png', width=650, height=500)
pie(pk$score, labels=paste0(pk$country,' (',pk$score,'%)'), col=rainbow(4), main='Political Knowledge by Country')
dev.off(); cat('Generated pie_chart.png\n')
```

## Execution Output
```text
$ Rscript exp38.R
country score
1 Denmark    32
2 Finland    27
3      UK    25
4      US    16
null device 
          1 
Generated pie_chart.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](pie_chart.png)
