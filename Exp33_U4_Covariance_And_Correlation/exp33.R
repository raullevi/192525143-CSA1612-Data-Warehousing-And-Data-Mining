ph <- data.frame(A=c(18,2,20), B=c(22,28,10), C=c(20,40,40))
cat('cov(B,C)=', cov(ph$B, ph$C), '| cor(B,C)=', cor(ph$B, ph$C), '\n')
print(cov(ph)); print(cor(ph))
