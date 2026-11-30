del <- data.frame(n.prod=c(7,3,3,4,6,7,2,7,30,5,16,10), distance=c(560,220,340,80,150,330,110,210,1460,605,688,215), delTime=c(16.68,11.50,12.03,14.88,13.75,18.11,8.00,17.83,79.24,21.50,40.33,21.00))
m <- lm(delTime ~ n.prod + distance, data=del); print(coef(m))
cat('Predicted delTime (n.prod=9, distance=450) =', predict(m, data.frame(n.prod=9, distance=450)), '\n')
