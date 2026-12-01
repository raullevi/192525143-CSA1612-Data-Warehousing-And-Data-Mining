# Experiment 15 (Unit 3): Employee Data Frame Creation, str() & Row/Column Slicing

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To create an employee data frame, inspect its structure, and extract specific rows and columns.

## R Source Code (`exp15.R`)
```r
emp <- data.frame(emp_id=1:5, emp_name=c('Ricky','Danish','Mini','Ryan','Gary'), salary=c(643.3,515.2,671.0,729.0,943.25), start_date=as.Date(c('2012-01-01','2013-09-23','2014-11-15','2014-05-11','2015-03-27')))
str(emp); print(data.frame(emp$emp_name, emp$salary))
print(emp[1:2,]); print(emp[c(3,5), c(2,4)])
```

## Execution Output
```text
$ Rscript exp15.R
'data.frame':	5 obs. of  4 variables:
 $ emp_id    : int  1 2 3 4 5
 $ emp_name  : chr  "Ricky" "Danish" "Mini" "Ryan" ...
 $ salary    : num  643 515 671 729 943
 $ start_date: Date, format: "2012-01-01" "2013-09-23" ...
  emp.emp_name emp.salary
1        Ricky     643.30
2       Danish     515.20
3         Mini     671.00
4         Ryan     729.00
5         Gary     943.25
  emp_id emp_name salary start_date
1      1    Ricky  643.3 2012-01-01
2      2   Danish  515.2 2013-09-23
  emp_name start_date
3     Mini 2014-11-15
5     Gary 2015-03-27
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

