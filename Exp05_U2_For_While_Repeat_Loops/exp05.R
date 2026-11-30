for (i in 1:7) print(i^3)
for (n in names(iris)) print(paste0(n, ' (', nchar(n), ')'))
x <- 0; while (x < 35) { x <- x + 1; if (x == 7) next; if (x <= 12) print(x) }
set.seed(23); r <- rnorm(3); k <- 1; repeat { print(r); k <- k + 1; if (k > 10) break }
