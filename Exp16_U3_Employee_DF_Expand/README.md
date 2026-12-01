# Experiment 16 (Unit 3): Expanding Employee Data Frame (Add Column & Add Rows)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To add a 'dept' column and bind new employee rows using rbind().

## R Source Code (`exp16.R`)
```r
emp <- data.frame(emp_id=1:5, emp_name=c('Ricky','Danish','Mini','Ryan','Gary'), salary=c(643.3,515.2,671.0,729.0,943.25), start_date=as.Date(c('2012-01-01','2013-09-23','2014-11-15','2014-05-11','2015-03-27')))
emp$dept <- c('IT','Operations','IT','HR','Finance')
emp_new <- data.frame(emp_id=6:8, emp_name=c('Rasmi','Pranab','Tusar'), salary=c(578.0,722.5,632.8), start_date=as.Date(c('2013-05-21','2013-07-30','2014-06-17')), dept=c('IT','Operations','Finance'))
print(rbind(emp, emp_new))
```

## Execution Output
```text
$ Rscript exp16.R
emp_id emp_name salary start_date       dept
1      1    Ricky 643.30 2012-01-01         IT
2      2   Danish 515.20 2013-09-23 Operations
3      3     Mini 671.00 2014-11-15         IT
4      4     Ryan 729.00 2014-05-11         HR
5      5     Gary 943.25 2015-03-27    Finance
6      6    Rasmi 578.00 2013-05-21         IT
7      7   Pranab 722.50 2013-07-30 Operations
8      8    Tusar 632.80 2014-06-17    Finance
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

