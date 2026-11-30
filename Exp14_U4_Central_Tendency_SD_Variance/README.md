# Experiment 14 (Unit 4): Central Tendency (Mean, Weighted Mean, Median, Mode) & Spread (SD, Var)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To compute mean, weighted arithmetic mean, median, mode, standard deviation, and variance on survey, computer, age, and body fat data.

## R Source Code (`exp14.R`)
```r
cat('Mean =', mean(c(90,50,70,80,70,60,20,30,80,90,20)), '\n')
cat('Weighted Mean =', weighted.mean(c(4,6,8,10,12), c(8,25,45,18,4)), '\n')
age <- c(13,15,16,16,19,20,20,21,22,22,25,25,25,25,30,33,33,35,35,35,35,36,40,45,46,52,70)
cat('Median =', median(age), '\n')
sc <- c(8,5,8,5,7,6,7,7,5,7,5,5,6,6,9,8,9,7,9,9,6,8,6,6,7); u <- unique(sc)
cat('Mode =', u[which.max(tabulate(match(sc, u)))], '\n')
a18 <- c(23,23,27,27,39,41,47,49,50,52,54,54,56,57,58,58,60,61)
f18 <- c(9.5,26.5,7.8,17.8,31.4,25.9,27.4,27.2,31.2,34.6,42.5,28.8,33.4,30.2,34.1,32.9,41.2,35.7)
cat('SD(age)=', sd(a18), 'Var(age)=', var(a18), 'SD(fat)=', sd(f18), 'Var(fat)=', var(f18), '\n')
```

## Execution Output
```text
$ Rscript exp14.R
Mean = 60 
Weighted Mean = 7.7 
Median = 25 
Mode = 7 
SD(age)= 13.21862 Var(age)= 174.732 SD(fat)= 9.254395 Var(fat)= 85.64382
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

