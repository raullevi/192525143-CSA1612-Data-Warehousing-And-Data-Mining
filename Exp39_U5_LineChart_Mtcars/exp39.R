png('line_chart_mtcars.png', width=650, height=500)
plot(mtcars$mpg, type='o', col='red', xlab='Car Index', ylab='Value', main='Line Chart: mpg vs qsec', ylim=c(10,36))
lines(mtcars$qsec, type='o', col='green'); legend('topright', c('mpg','qsec'), col=c('red','green'), lty=1, pch=1)
dev.off(); cat('Generated line_chart_mtcars.png\n')
