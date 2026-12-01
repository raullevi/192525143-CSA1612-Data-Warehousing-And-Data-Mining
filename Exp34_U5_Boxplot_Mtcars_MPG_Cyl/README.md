# Experiment 34 (Unit 5): Boxplot Visualization: mpg vs cyl (mtcars)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To plot a boxplot showing the relationship between miles per gallon (mpg) and cylinders (cyl).

## R Source Code (`exp34.R`)
```r
print(head(mtcars[, c('mpg','cyl')]))
png('boxplot.png', width=650, height=500)
boxplot(mpg ~ cyl, data=mtcars, xlab='Number of Cylinders', ylab='Miles Per Gallon', main='Mileage Data', col=c('skyblue','lightgreen','salmon'))
dev.off(); cat('Generated boxplot.png\n')
```

## Execution Output
```text
$ Rscript exp34.R
mpg cyl
Mazda RX4         21.0   6
Mazda RX4 Wag     21.0   6
Datsun 710        22.8   4
Hornet 4 Drive    21.4   6
Hornet Sportabout 18.7   8
Valiant           18.1   6
null device 
          1 
Generated boxplot.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](boxplot.png)
