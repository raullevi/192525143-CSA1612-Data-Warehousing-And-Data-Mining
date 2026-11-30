# Experiment 23 (Unit 5): Multiple Linear Regression (Delivery Time Prediction)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To build a multiple regression model predicting delTime from n.prod and distance, and predict delTime for n.prod=9, distance=450.

## R Source Code (`exp23.R`)
```r
del <- data.frame(n.prod=c(7,3,3,4,6,7,2,7,30,5,16,10), distance=c(560,220,340,80,150,330,110,210,1460,605,688,215), delTime=c(16.68,11.50,12.03,14.88,13.75,18.11,8.00,17.83,79.24,21.50,40.33,21.00))
m <- lm(delTime ~ n.prod + distance, data=del); print(coef(m))
cat('Predicted delTime (n.prod=9, distance=450) =', predict(m, data.frame(n.prod=9, distance=450)), '\n')
```

## Execution Output
```text
$ Rscript exp23.R
(Intercept)      n.prod    distance 
 1.74123927  1.86784158  0.01352073 
Predicted delTime (n.prod=9, distance=450) = 24.63614
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

