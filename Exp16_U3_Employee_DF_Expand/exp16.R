emp <- data.frame(emp_id=1:5, emp_name=c('Ricky','Danish','Mini','Ryan','Gary'), salary=c(643.3,515.2,671.0,729.0,943.25), start_date=as.Date(c('2012-01-01','2013-09-23','2014-11-15','2014-05-11','2015-03-27')))
emp$dept <- c('IT','Operations','IT','HR','Finance')
emp_new <- data.frame(emp_id=6:8, emp_name=c('Rasmi','Pranab','Tusar'), salary=c(578.0,722.5,632.8), start_date=as.Date(c('2013-05-21','2013-07-30','2014-06-17')), dept=c('IT','Operations','Finance'))
print(rbind(emp, emp_new))
