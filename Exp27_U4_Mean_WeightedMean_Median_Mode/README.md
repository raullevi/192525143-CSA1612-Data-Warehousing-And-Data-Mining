# Experiment 27 (Unit 4): Central Tendency: Mean, Weighted Mean, Median & Mode

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To calculate arithmetic mean, weighted mean, median, and mode on given datasets.

## R Source Code (`exp27.R`)
```r
cat('Mean =', mean(c(90,50,70,80,70,60,20,30,80,90,20)), '\n')
cat('Weighted Mean =', weighted.mean(c(4,6,8,10,12), c(8,25,45,18,4)), '\n')
cat('Median =', median(c(13,15,16,16,19,20,20,21,22,22,25,25,25,25,30,33,33,35,35,35,35,36,40,45,46,52,70)), '\n')
sc <- c(8,5,8,5,7,6,7,7,5,7,5,5,6,6,9,8,9,7,9,9,6,8,6,6,7); u <- unique(sc)
cat('Mode =', u[which.max(tabulate(match(sc, u)))], '\n')
```

## Execution Output
```text
$ Rscript exp27.R
Mean = 60 
Weighted Mean = 7.7 
Median = 25 
Mode = 7
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

