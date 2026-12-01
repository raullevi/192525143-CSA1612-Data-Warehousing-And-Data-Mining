# Experiment 11 (Unit 2): apply() Summary Tables on Titanic Casualties Dataset

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To aggregate Titanic counts by Sex, Survived vs Sex, and Age vs Sex using apply().

## R Source Code (`exp11.R`)
```r
print(apply(Titanic, 2, sum))
print(apply(Titanic, c(2, 4), sum))
print(apply(Titanic, c(3, 2), sum))
```

## Execution Output
```text
$ Rscript exp11.R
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
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

