k2c <- function(t) t - 273.15; f2k <- function(t) (t - 32)*(5/9) + 273.15; f2c <- function(t) k2c(f2k(t))
cat('100F =', f2c(100), 'C\n')
to_bin <- function(n) { if (n > 1) to_bin(as.integer(n/2)); cat(n %% 2) }
cat('52 in binary = '); to_bin(52); cat('\n')
