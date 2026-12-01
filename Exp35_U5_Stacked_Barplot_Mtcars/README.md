# Experiment 35 (Unit 5): Stacked Barplot: Car Distribution by Gears and VS

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To create a stacked barplot with colors and legend for mtcars gears and vs.

## R Source Code (`exp35.R`)
```r
counts <- table(mtcars$vs, mtcars$gear); print(counts)
png('stacked_barplot.png', width=650, height=500)
barplot(counts, main='Car Distribution by Gears and VS', xlab='Number of Gears', col=c('darkblue','red'), legend=rownames(counts))
dev.off(); cat('Generated stacked_barplot.png\n')
```

## Execution Output
```text
$ Rscript exp35.R
3  4  5
  0 12  2  4
  1  3 10  1
null device 
          1 
Generated stacked_barplot.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](stacked_barplot.png)
