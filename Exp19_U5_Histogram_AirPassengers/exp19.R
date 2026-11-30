png('histogram_airpassengers.png', width=700, height=550)
hist(AirPassengers, main='Histogram for Air Passengers', xlab='Passengers', border='blue', col='green', las=1, breaks=c(100, seq(200, 700, 150)))
dev.off(); cat('Generated histogram_airpassengers.png\n')
