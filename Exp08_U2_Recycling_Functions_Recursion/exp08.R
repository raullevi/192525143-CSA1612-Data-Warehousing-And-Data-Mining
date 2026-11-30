suppressWarnings({ print(c(3,5,6,8)+c(3,3,3)); print(c(1:6)+c(1,3)); print(c(1:5)+c(1,3)); print(c(1,2,3)*c(0,3,6)); print(c(1,3,5)*c(2,4)) })
k2c <- function(t) t - 273.15; f2k <- function(t) (t - 32)*(5/9) + 273.15; f2c <- function(t) k2c(f2k(t))
cat('100F in C =', f2c(100), '\n')
to_bin <- function(n) { if (n > 1) to_bin(as.integer(n/2)); cat(n %% 2) }
cat('Binary of 52: '); to_bin(52); cat('\n')
