# Experiment 12 (Unit 2): lapply, sapply, mapply on mtcars & tapply on iris

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To find column minimums of mtcars via lapply/sapply/mapply and species means of iris via tapply().

## R Source Code (`exp12.R`)
```r
l <- lapply(mtcars, min); s <- sapply(mtcars, min); m <- mapply(min, mtcars)
print(s); print(m); print(sapply(list(l, s, m), class))
print(tapply(iris$Sepal.Length, iris$Species, mean))
print(tapply(iris$Petal.Length, iris$Species, mean))
```

## Execution Output
```text
$ Rscript exp12.R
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

