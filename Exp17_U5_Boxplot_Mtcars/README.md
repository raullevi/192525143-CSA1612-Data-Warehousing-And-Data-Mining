# Experiment 17 (Unit 5): Boxplot Visualization of Mileage (mpg) vs Cylinders (cyl)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To create a boxplot illustrating the relationship between mpg and number of cylinders using the mtcars dataset.

## R Source Code (`exp17.R`)
```r
print(head(mtcars[, c('mpg', 'cyl')]))
png('boxplot.png', width=700, height=550)
boxplot(mpg ~ cyl, data=mtcars, xlab='Number of Cylinders', ylab='Miles Per Gallon', main='Mileage Data', col=c('skyblue','lightgreen','salmon'))
dev.off(); cat('Generated boxplot.png\n')
```

## Execution Output
```text
$ Rscript exp17.R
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
