# Experiment 22 (Unit 5): Simple Linear Regression (Water Mortality vs Hardness)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To fit a linear regression model predicting mortality from water hardness, predict for hardness=54 and 88, and plot the regression line.

## R Source Code (`exp22.R`)
```r
water <- data.frame(mortality=c(1247,1668,1466,1800,1609,1558,1807,1299,1637,1359,1392,1755,1519,1307,1254,1491,1555,1428,1318,1260), hardness=c(105,17,5,14,18,10,15,78,13,84,73,12,21,78,96,20,39,39,122,21))
rel <- lm(mortality ~ hardness, data=water); print(coef(rel))
print(predict(rel, data.frame(hardness=c(54, 88))))
png('linear_regression_water.png', width=700, height=550)
plot(water$hardness, water$mortality, col='blue', pch=16, main='Mortality vs Hardness Regression', xlab='Hardness', ylab='Mortality'); abline(rel, col='red', lwd=2)
dev.off(); cat('Generated linear_regression_water.png\n')
```

## Execution Output
```text
$ Rscript exp22.R
(Intercept)    hardness 
1646.850837   -3.645474 
       1        2 
1449.995 1326.049 
null device 
          1 
Generated linear_regression_water.png
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](linear_regression_water.png)
