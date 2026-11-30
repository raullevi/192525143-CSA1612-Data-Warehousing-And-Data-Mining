# Experiment 02 (Unit 1): Lists, 2x2 Matrices, 3D Food Array & Employee Data Frame

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To create lists, perform 2x2 matrix algebra, build a 3D labelled array, and construct a 5-row employee data frame.

## R Source Code (`exp02.R`)
```r
print(list(c(10, 20, 30, 40)))
x <- matrix(c(3, 2, 4, 5), 2, 2); y <- matrix(c(6, 7, 5, 4), 2, 2)
print(2 * x); print(y * y); print(t(y)); print(x %*% y)
ar <- array(1:27, c(3,3,3), list(c('Pizza','Sandwich','Idly'), c('Vada','Dosa','Poori'), c('Bread','Biriyani','Chicken65')))
print(ar[,,1])
emp <- data.frame(Id=1:5, Name=c('Mala','Raj','Kala','Mani','Hasid'), Occupation=c('Doctor','Software Engineer','Pilot','Driver','Teacher'))
print(emp)
```

## Execution Output
```text
$ Rscript exp02.R
[[1]]
[1] 10 20 30 40

     [,1] [,2]
[1,]    6    8
[2,]    4   10
     [,1] [,2]
[1,]   36   25
[2,]   49   16
     [,1] [,2]
[1,]    6    7
[2,]    5    4
     [,1] [,2]
[1,]   46   31
[2,]   47   30
         Vada Dosa Poori
Pizza       1    4     7
Sandwich    2    5     8
Idly        3    6     9
  Id  Name        Occupation
1  1  Mala            Doctor
2  2   Raj Software Engineer
3  3  Kala             Pilot
4  4  Mani            Driver
5  5 Hasid           Teacher
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

