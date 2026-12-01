# Experiment 25 (Unit 3): Set Operations (setdiff, intersect, union) & .rda File I/O

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To compare vectors via setdiff/intersect/union and save/load a data frame to data.rda.

## R Source Code (`exp25.R`)
```r
a <- c('a','b','c','d','e'); b <- c('d','e','f','g')
print(setdiff(a, b)); print(intersect(a, b)); print(union(a, b))
df <- data.frame(a=1:3, b=4:6); save(df, file='data.rda'); load('data.rda')
print(file.info('data.rda')[, c('size', 'isdir')])
```

## Execution Output
```text
$ Rscript exp25.R
[1] "a" "b" "c"
[1] "d" "e"
[1] "a" "b" "c" "d" "e" "f" "g"
         size isdir
data.rda  195 FALSE
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

