x <- matrix(1:9, 3, 3); y <- matrix(9:1, 3, 3)
print(2 * x); print(y * y); print(t(y)); print(x %*% y)
res <- array(c(c(8,9,1), 20:25), c(3,3,2), list(c('R1','R2','R3'), c('C1','C2','C3'), c('M1','M2')))
print(res)
