a <- c('a','b','c','d','e'); b <- c('d','e','f','g')
print(setdiff(a, b)); print(intersect(a, b)); print(union(a, b))
df <- data.frame(a=1:3, b=4:6); save(df, file='data.rda'); load('data.rda')
print(file.info('data.rda')[, c('size', 'isdir')])
