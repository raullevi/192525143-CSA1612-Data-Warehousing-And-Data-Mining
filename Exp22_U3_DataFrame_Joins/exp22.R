df1 <- data.frame(numid=c(12,14,10,11)); df2 <- data.frame(numid=c(13,15,11,12))
print(merge(df1, df2, by='numid', all.x=TRUE)); print(merge(df1, df2, by='numid', all.y=TRUE))
print(merge(df1, df2, by='numid', all=TRUE)); print(merge(df1, df2, by=NULL))
