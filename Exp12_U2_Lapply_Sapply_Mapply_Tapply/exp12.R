l <- lapply(mtcars, min); s <- sapply(mtcars, min); m <- mapply(min, mtcars)
print(s); print(m); print(sapply(list(l, s, m), class))
print(tapply(iris$Sepal.Length, iris$Species, mean))
print(tapply(iris$Petal.Length, iris$Species, mean))
