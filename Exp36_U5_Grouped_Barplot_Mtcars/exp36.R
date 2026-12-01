counts <- table(mtcars$vs, mtcars$gear); print(counts)
png('grouped_barplot.png', width=650, height=500)
barplot(counts, main='Car Distribution by Gears and VS (Grouped)', xlab='Number of Gears', col=c('darkblue','red'), legend=rownames(counts), beside=TRUE)
dev.off(); cat('Generated grouped_barplot.png\n')
