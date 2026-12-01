# Experiment 07 (Unit 2): For Loops: Cubes of 1:7 & Iris Column Name Lengths

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To print cubes of numbers 1 to 7 and display iris column names with their character counts.

## R Source Code (`exp07.R`)
```r
for (i in 1:7) print(i^3)
for (n in names(iris)) print(paste0(n, ' (', nchar(n), ')'))
```

## Execution Output
```text
$ Rscript exp07.R
[1] 1
[1] 8
[1] 27
[1] 64
[1] 125
[1] 216
[1] 343
[1] "Sepal.Length (12)"
[1] "Sepal.Width (11)"
[1] "Petal.Length (12)"
[1] "Petal.Width (11)"
[1] "Species (7)"
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

