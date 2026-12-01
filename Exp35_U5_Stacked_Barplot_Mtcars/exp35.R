counts <- table(mtcars$vs, mtcars$gear); print(counts)
png('stacked_barplot.png', width=650, height=500)
barplot(counts, main='Car Distribution by Gears and VS', xlab='Number of Gears', col=c('darkblue','red'), legend=rownames(counts))
dev.off(); cat('Generated stacked_barplot.png\n')
