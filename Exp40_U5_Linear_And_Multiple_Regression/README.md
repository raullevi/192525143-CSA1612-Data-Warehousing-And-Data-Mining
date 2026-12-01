# Experiment 40 (Unit 5): Simple Linear Regression (water) & Multiple Regression (delivery)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To fit linear regression on water (mortality ~ hardness) and multiple regression on delivery (delTime ~ n.prod + distance).

## R Source Code (`exp40.R`)
```r
w <- data.frame(mortality=c(1247,1668,1466,1800,1609,1558,1807,1299,1637,1359,1392,1755,1519,1307,1254,1491,1555,1428,1318,1260), hardness=c(105,17,5,14,18,10,15,78,13,84,73,12,21,78,96,20,39,39,122,21))
rel <- lm(mortality ~ hardness, data=w); print(coef(rel)); print(predict(rel, data.frame(hardness=c(54,88))))
png('linear_regression_water.png', width=650, height=500); plot(w$hardness, w$mortality, col='blue', pch=16, main='Mortality vs Hardness', xlab='Hardness', ylab='Mortality'); abline(rel, col='red', lwd=2); dev.off()
del <- data.frame(n.prod=c(7,3,3,4,6,7,2,7,30,5,16,10), distance=c(560,220,340,80,150,330,110,210,1460,605,688,215), delTime=c(16.68,11.50,12.03,14.88,13.75,18.11,8.00,17.83,79.24,21.50,40.33,21.00))
m <- lm(delTime ~ n.prod + distance, data=del); print(coef(m)); cat('Pred delTime(9,450)=', predict(m, data.frame(n.prod=9, distance=450)), '\n')
```

## Execution Output
```text
$ Rscript exp40.R
(Intercept)    hardness 
1646.850837   -3.645474 
       1        2 
1449.995 1326.049 
null device 
          1 
(Intercept)      n.prod    distance 
 1.74123927  1.86784158  0.01352073 
Pred delTime(9,450)= 24.63614
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
![Plot](linear_regression_water.png)
