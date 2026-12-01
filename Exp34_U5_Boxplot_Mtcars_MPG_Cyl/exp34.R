print(head(mtcars[, c('mpg','cyl')]))
png('boxplot.png', width=650, height=500)
boxplot(mpg ~ cyl, data=mtcars, xlab='Number of Cylinders', ylab='Miles Per Gallon', main='Mileage Data', col=c('skyblue','lightgreen','salmon'))
dev.off(); cat('Generated boxplot.png\n')
