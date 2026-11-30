# Experiment 18 (Unit 5): Stacked and Grouped Barplots (Car Distribution by Gears & VS)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To generate stacked and grouped barplots for gear vs engine shape (vs) in mtcars with colors and legends.

## R Source Code (`exp18.R`)
```r
counts <- table(mtcars$vs, mtcars$gear); print(counts)
png('stacked_barplot.png', width=650, height=550)
barplot(counts, main='Car Distribution by Gears and VS (Stacked)', xlab='Number of Gears', col=c('darkblue','red'), legend=rownames(counts))
dev.off()
png('grouped_barplot.png', width=650, height=550)
barplot(counts, main='Car Distribution by Gears and VS (Grouped)', xlab='Number of Gears', col=c('darkblue','red'), legend=rownames(counts), beside=TRUE)
dev.off(); cat('Generated stacked_barplot.png and grouped_barplot.png\n')
```

## Execution Output
```text
$ Rscript exp18.R
3  4  5
  0 12  2  4
  1  3 10  1
null device 
          1 
null device 
          1 
Generated stacked_barplot.png and grouped_barplot.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](grouped_barplot.png)
![Plot](stacked_barplot.png)
