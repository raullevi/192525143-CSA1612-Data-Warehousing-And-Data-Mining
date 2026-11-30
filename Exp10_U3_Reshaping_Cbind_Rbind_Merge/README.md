# Experiment 10 (Unit 3): Data Reshaping with cbind(), rbind() & Relational merge()

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
To reshape address vectors using cbind()/rbind() and merge producer and movie data frames by surname.

## R Source Code (`exp10.R`)
```r
old <- data.frame(city=c('delhi','bangalore','chennai','mumbai'), zipcode=c(123456,789654,698748,456986))
new <- data.frame(city=c('punjab','kerala'), zipcode=c(456978,569875)); print(rbind(old, new))
prod <- data.frame(surname=c('Spielberg','Scorsese','Hitchcock','Tarantino','Polanski'), nationality=c('US','US','UK','US','Poland'))
mov <- data.frame(surname=c('Spielberg','Scorsese','Hitchcock','Hitchcock','Spielberg','Tarantino','Polanski'), title=c('Super 8','Taxi Driver','Psycho','North by Northwest','Catch Me If You Can','Reservoir Dogs','Chinatown'))
m1 <- merge(prod, mov, by='surname'); print(m1); print(dim(m1))
```

## Execution Output
```text
$ Rscript exp10.R
city zipcode
1     delhi  123456
2 bangalore  789654
3   chennai  698748
4    mumbai  456986
5    punjab  456978
6    kerala  569875
    surname nationality               title
1 Hitchcock          UK              Psycho
2 Hitchcock          UK  North by Northwest
3  Polanski      Poland           Chinatown
4  Scorsese          US         Taxi Driver
5 Spielberg          US             Super 8
6 Spielberg          US Catch Me If You Can
7 Tarantino          US      Reservoir Dogs
[1] 7 3
```

## Output Screenshot
![Terminal Output](output_screenshot.png)

