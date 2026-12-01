cat('NA count =', sum(is.na(c(1, NA, 2, NA, 2, NA, 1, NA, 2, 1))), '\n')
ab <- data.frame(a=c(10,20,10,10,40,50,20,30), b=c(10,30,10,20,0,50,30,30))
print(duplicated(ab)); print(unique(ab))
aq <- airquality; aq[, c('Solar.R','Wind')] <- NULL; print(head(aq[order(aq[,1]),], 6))
