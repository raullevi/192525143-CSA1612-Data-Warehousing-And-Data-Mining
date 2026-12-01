# Experiment 03 (Unit 1): 3D Favourite Food Array & 5-Employee Data Frame

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To construct a 3x3x3 labelled array of food names and a 5-row Sonar employee data frame.

## R Source Code (`exp03.R`)
```r
ar <- array(1:27, c(3,3,3), list(c('Pizza','Sandwich','Idly'), c('Vada','Dosa','Poori'), c('Bread','Biriyani','Chicken65')))
print(ar[,,1])
emp <- data.frame(Id=1:5, Name=c('Mala','Raj','Kala','Mani','Hasid'), Occupation=c('Doctor','Software Engineer','Pilot','Driver','Teacher'))
print(emp)
```

## Execution Output
```text
$ Rscript exp03.R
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

