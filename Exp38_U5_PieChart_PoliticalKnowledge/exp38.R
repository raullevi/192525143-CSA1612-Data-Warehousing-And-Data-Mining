pk <- data.frame(country=c('Denmark','Finland','UK','US'), score=c(32,27,25,16)); print(pk)
png('pie_chart.png', width=650, height=500)
pie(pk$score, labels=paste0(pk$country,' (',pk$score,'%)'), col=rainbow(4), main='Political Knowledge by Country')
dev.off(); cat('Generated pie_chart.png\n')
