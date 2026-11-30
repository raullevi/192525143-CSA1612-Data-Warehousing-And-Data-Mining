set.seed(3); while (TRUE) { x <- rnorm(1); print(x); if (x > 1) break }
set.seed(3); while (TRUE) { x <- rnorm(1); if (x < 0) next; print(x); if (x > 1) break }
for (i in mtcars$disp) { if (i < 160) next; print(i) }
for (i in mtcars$disp) { if (i < 160) break; print(i) }
vowel_idx <- function(z) if (z=='a') 1 else if (z=='e') 2 else if (z=='i') 3 else if (z=='o') 4 else 5
print(vowel_idx('i')); print(vowel_idx('u'))
