# Experiment 07 (Unit 2): Apply Family Functions (apply, lapply, sapply, mapply, tapply)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To summarize Titanic casualties with apply(), compute mtcars minimums via lapply/sapply/mapply, and group iris means with tapply().

## R Source Code (`exp07.R`)
```r
print(apply(Titanic, 2, sum)); print(apply(Titanic, c(2,4), sum)); print(apply(Titanic, c(3,2), sum))
l <- lapply(mtcars, min); s <- sapply(mtcars, min); m <- mapply(min, mtcars)
print(s); print(m); print(sapply(list(l, s, m), class))
print(tapply(iris$Sepal.Length, iris$Species, mean))
print(tapply(iris$Petal.Length, iris$Species, mean))
```

## Execution Output
```text
$ Rscript exp07.R
Male Female 
  1731    470 
        Survived
Sex        No Yes
  Male   1364 367
  Female  126 344
       Sex
Age     Male Female
  Child   64     45
  Adult 1667    425
   mpg    cyl   disp     hp   drat     wt   qsec     vs     am   gear   carb 
10.400  4.000 71.100 52.000  2.760  1.513 14.500  0.000  0.000  3.000  1.000 
   mpg    cyl   disp     hp   drat     wt   qsec     vs     am   gear   carb 
10.400  4.000 71.100 52.000  2.760  1.513 14.500  0.000  0.000  3.000  1.000 
[1] "list"    "numeric" "numeric"
    setosa versicolor  virginica 
     5.006      5.936      6.588 
    setosa versicolor  virginica 
     1.462      4.260      5.552
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

