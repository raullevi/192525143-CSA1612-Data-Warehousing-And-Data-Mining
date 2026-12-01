# Experiment 33 (Unit 4): Sample Covariance & Correlation Matrix (Photograph Preference)

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To compute sample covariance and correlation between preferences B and C and across the full matrix.

## R Source Code (`exp33.R`)
```r
ph <- data.frame(A=c(18,2,20), B=c(22,28,10), C=c(20,40,40))
cat('cov(B,C)=', cov(ph$B, ph$C), '| cor(B,C)=', cor(ph$B, ph$C), '\n')
print(cov(ph)); print(cor(ph))
```

## Execution Output
```text
$ Rscript exp33.R
cov(B,C)= -20 | cor(B,C)= -0.1889822 
          A   B         C
A  97.33333 -74 -46.66667
B -74.00000  84 -20.00000
C -46.66667 -20 133.33333
           A          B          C
A  1.0000000 -0.8183918 -0.4096440
B -0.8183918  1.0000000 -0.1889822
C -0.4096440 -0.1889822  1.0000000
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

