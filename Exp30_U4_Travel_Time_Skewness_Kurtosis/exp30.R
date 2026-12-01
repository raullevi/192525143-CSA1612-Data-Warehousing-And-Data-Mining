t <- c(46.45,34.34,30,56,12,44.67,43,36.45,48,35.67,37.23,32.7,39.20,40.01,45.02,34.12,33.19)
cat('Skewness =', mean((t-mean(t))^3)/sd(t)^3, '| Kurtosis =', mean((t-mean(t))^4)/sd(t)^4 - 3, '\n')
png('travel_hist.png', width=650, height=500); hist(t, col='steelblue', main='Travel Time Histogram', xlab='Time (min)'); dev.off()
