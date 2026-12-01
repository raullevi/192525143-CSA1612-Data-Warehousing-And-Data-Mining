for (i in mtcars$disp) { if (i < 160) next; print(i) }
for (i in mtcars$disp) { if (i < 160) break; print(i) }
v <- function(z) if (z=='a') 1 else if (z=='e') 2 else if (z=='i') 3 else if (z=='o') 4 else 5
cat('z=i ->', v('i'), '| z=u ->', v('u'), '\n')
