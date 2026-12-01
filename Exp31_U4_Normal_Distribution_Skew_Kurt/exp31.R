set.seed(42); s <- rnorm(5000, mean=70, sd=7.2)
cat('Skewness =', mean((s-mean(s))^3)/sd(s)^3, '| Kurtosis =', mean((s-mean(s))^4)/sd(s)^4 - 3, '\n')
png('normal_hist.png', width=650, height=500); hist(s, freq=FALSE, col='tomato', main='Normal Sample (n=5000, mu=70, sd=7.2)', xlab='Value'); dev.off()
