ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily'), score=c(12.5,9,16.5,12,9), attempts=c(1,NA,2,NA,2), qualify=c('yes','no','yes','no','no'))
ex[is.na(ex)] <- 3; colnames(ex)[1:2] <- c('student_name', 'avg_score')
print(ex)
