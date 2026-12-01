set.seed(3); while (TRUE) { x <- rnorm(1); print(x); if (x > 1) break }
set.seed(3); while (TRUE) { x <- rnorm(1); if (x < 0) next; print(x); if (x > 1) break }
