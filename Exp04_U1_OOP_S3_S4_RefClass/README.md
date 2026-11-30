# Experiment 04 (Unit 1): Object-Oriented Programming in R (S3, S4 & Reference Class)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To define and instantiate objects of class 'fruit' using S3, S4, and Reference Class systems in R.

## R Source Code (`exp04.R`)
```r
f_s3 <- list(name='mango', quantity=11, cost=36.5); class(f_s3) <- 'fruit'; print(f_s3)
setClass('fruit', slots=list(name='character', quantity='numeric', cost='numeric'))
f_s4 <- new('fruit', name='mango', quantity=11, cost=36.5); print(f_s4)
FruitRef <- setRefClass('fruitRef', fields=list(name='character', quantity='numeric', cost='numeric'))
f_ref <- FruitRef$new(name='mango', quantity=11, cost=36.5); print(f_ref)
```

## Execution Output
```text
$ Rscript exp04.R
$name
[1] "mango"

$quantity
[1] 11

$cost
[1] 36.5

attr(,"class")
[1] "fruit"
An object of class "fruit"
Slot "name":
[1] "mango"

Slot "quantity":
[1] 11

Slot "cost":
[1] 36.5

Reference class object of class "fruitRef"
Field "name":
[1] "mango"
Field "quantity":
[1] 11
Field "cost":
[1] 36.5
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

