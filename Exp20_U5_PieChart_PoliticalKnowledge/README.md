# Experiment 20 (Unit 5): Pie Chart Visualization for Political Knowledge Dataset

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To visualize country-wise Political Knowledge scores using a labeled color pie chart.

## R Source Code (`exp20.R`)
```r
pk <- data.frame(country=c('Denmark','Finland','UK','US'), score=c(32,27,25,16))
print(pk)
png('pie_chart_political_knowledge.png', width=650, height=550)
pie(pk$score, labels=paste0(pk$country, ' (', pk$score, '%)'), col=rainbow(nrow(pk)), main='Political Knowledge by Country')
dev.off(); cat('Generated pie_chart_political_knowledge.png\n')
```

## Execution Output
```text
$ Rscript exp20.R
country score
1 Denmark    32
2 Finland    27
3      UK    25
4      US    16
null device 
          1 
Generated pie_chart_political_knowledge.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](pie_chart_political_knowledge.png)
