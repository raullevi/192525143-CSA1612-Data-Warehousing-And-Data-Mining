set.seed(10); S <- data.frame(age=sample(c('0-15','16-29','30-44','65+'),177,T), sex=sample(c('Male','Female'),177,T), country=sample(c('Scotland','Wales','N. Ireland'),177,T), Health=sample(c('Good','Average','Poor'),177,T))
print(table(S$sex)); print(addmargins(table(S$country, S$Health)))
print(addmargins(table(S$age, S$Health)))
