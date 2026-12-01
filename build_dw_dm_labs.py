#!/usr/bin/env python3
"""
build_dw_dm_labs.py
Builds all 40 R Programming Lab Experiments (Units 1-5) for:
  CSA1612 - Data Warehousing and Data Mining (R Programming)
  Student: Rakul K (192525143) | SIMATS Engineering
Executes every .R script via Rscript, captures outputs + real R charts,
renders dark-mode terminal screenshots, creates READMEs, and generates
the comprehensive 40-experiment Word Lab Report (.docx).
"""

import os
import glob
import shutil
import subprocess
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

REPO_ROOT = "/Users/raul_levi/.gemini/antigravity/scratch/192525143-CSA1612-Data-Warehousing-And-Data-Mining"
OUTPUT_SS_DIR = os.path.join(REPO_ROOT, "output_ss")

EXPERIMENTS = [
    # --- UNIT 1 (Exp 01-06) ---
    {
        "num": 1, "unit": "Unit 1", "slug": "Exp01_U1_Basic_Math_Variables",
        "title": "Square Root, Variable Assignment & Operator Precedence",
        "aim": "To compute sqrt(729), assign Republic year of India to b, and evaluate arithmetic operator precedence.",
        "code": (
            "cat('sqrt(729) =', sqrt(729), '\\n')\n"
            "b <- 1950; cat('b =', b, '\\n')\n"
            "cat('x1 =', 2 - 1 * 2, '| x2 =', 6 / 3 - 2 + 1 * 0 + 3 / 3 - 3, '\\n')\n"
        ),
    },
    {
        "num": 2, "unit": "Unit 1", "slug": "Exp02_U1_List_And_2x2_Matrices",
        "title": "List Creation & 2x2 Matrix Algebra",
        "aim": "To create a numeric list and compute 2*x, y*y, t(y), and x %*% y on 2x2 matrices.",
        "code": (
            "print(list(c(10, 20, 30, 40)))\n"
            "x <- matrix(c(3, 2, 4, 5), 2, 2); y <- matrix(c(6, 7, 5, 4), 2, 2)\n"
            "print(2 * x); print(y * y); print(t(y)); print(x %*% y)\n"
        ),
    },
    {
        "num": 3, "unit": "Unit 1", "slug": "Exp03_U1_Food_Array_Employee_DF",
        "title": "3D Favourite Food Array & 5-Employee Data Frame",
        "aim": "To construct a 3x3x3 labelled array of food names and a 5-row Sonar employee data frame.",
        "code": (
            "ar <- array(1:27, c(3,3,3), list(c('Pizza','Sandwich','Idly'), c('Vada','Dosa','Poori'), c('Bread','Biriyani','Chicken65')))\n"
            "print(ar[,,1])\n"
            "emp <- data.frame(Id=1:5, Name=c('Mala','Raj','Kala','Mani','Hasid'), Occupation=c('Doctor','Software Engineer','Pilot','Driver','Teacher'))\n"
            "print(emp)\n"
        ),
    },
    {
        "num": 4, "unit": "Unit 1", "slug": "Exp04_U1_Sequence_Generation",
        "title": "Sequence & Repetition Generation (seq & rep)",
        "aim": "To generate integer, stepped, and repeated sequences using ':', seq(), and rep().",
        "code": (
            "print(7:11); print(seq(2, 9)); print(seq(6, -4, by=-2))\n"
            "print(rep(2, 4)); print(rep(c(1, 2), 4))\n"
        ),
    },
    {
        "num": 5, "unit": "Unit 1", "slug": "Exp05_U1_3x3_Matrices_Vector_Array",
        "title": "3x3 Matrix Operations & Two-Vector 3D Array",
        "aim": "To perform 3x3 matrix operations (2*x, y*y, t(y), x%*%y) and combine two unequal vectors into a 3D array.",
        "code": (
            "x <- matrix(1:9, 3, 3); y <- matrix(9:1, 3, 3)\n"
            "print(2 * x); print(y * y); print(t(y)); print(x %*% y)\n"
            "res <- array(c(c(8,9,1), 20:25), c(3,3,2), list(c('R1','R2','R3'), c('C1','C2','C3'), c('M1','M2')))\n"
            "print(res)\n"
        ),
    },
    {
        "num": 6, "unit": "Unit 1", "slug": "Exp06_U1_OOP_S3_S4_RefClass",
        "title": "Object-Oriented Programming in R (S3, S4 & Reference Class)",
        "aim": "To create 'fruit' objects using S3, S4 (setClass), and Reference Class (setRefClass).",
        "code": (
            "f3 <- list(name='mango', quantity=11, cost=36.5); class(f3) <- 'fruit'; print(f3)\n"
            "setClass('fruit', slots=list(name='character', quantity='numeric', cost='numeric'))\n"
            "print(new('fruit', name='mango', quantity=11, cost=36.5))\n"
            "FruitRef <- setRefClass('fruitRef', fields=list(name='character', quantity='numeric', cost='numeric'))\n"
            "print(FruitRef$new(name='mango', quantity=11, cost=36.5))\n"
        ),
    },
    # --- UNIT 2 (Exp 07-14) ---
    {
        "num": 7, "unit": "Unit 2", "slug": "Exp07_U2_For_Loop_Cubes_Iris",
        "title": "For Loops: Cubes of 1:7 & Iris Column Name Lengths",
        "aim": "To print cubes of numbers 1 to 7 and display iris column names with their character counts.",
        "code": (
            "for (i in 1:7) print(i^3)\n"
            "for (n in names(iris)) print(paste0(n, ' (', nchar(n), ')'))\n"
        ),
    },
    {
        "num": 8, "unit": "Unit 2", "slug": "Exp08_U2_While_And_Repeat_Loops",
        "title": "While Loop (Skip 7) & Repeat Loop (10 Iterations)",
        "aim": "To print numbers up to 35 skipping 7 using while, and repeat 3 random numbers 10 times using repeat.",
        "code": (
            "x <- 0; while (x < 35) { x <- x + 1; if (x == 7) next; if (x <= 12) print(x) }\n"
            "set.seed(23); r <- rnorm(3); k <- 1; repeat { print(r); k <- k + 1; if (k > 10) break }\n"
        ),
    },
    {
        "num": 9, "unit": "Unit 2", "slug": "Exp09_U2_While_Break_Next_Random",
        "title": "Break & Next Statements in Random Normal While Loops",
        "aim": "To break a while loop when rnorm(1) > 1 and skip negative numbers using next.",
        "code": (
            "set.seed(3); while (TRUE) { x <- rnorm(1); print(x); if (x > 1) break }\n"
            "set.seed(3); while (TRUE) { x <- rnorm(1); if (x < 0) next; print(x); if (x > 1) break }\n"
        ),
    },
    {
        "num": 10, "unit": "Unit 2", "slug": "Exp10_U2_For_If_Mtcars_And_IfElse",
        "title": "For-If Filtering on mtcars$disp & Nested If-Else Vowel Index",
        "aim": "To filter mtcars$disp >= 160 with next/break and evaluate nested if-else vowel indexing.",
        "code": (
            "for (i in mtcars$disp) { if (i < 160) next; print(i) }\n"
            "for (i in mtcars$disp) { if (i < 160) break; print(i) }\n"
            "v <- function(z) if (z=='a') 1 else if (z=='e') 2 else if (z=='i') 3 else if (z=='o') 4 else 5\n"
            "cat('z=i ->', v('i'), '| z=u ->', v('u'), '\\n')\n"
        ),
    },
    {
        "num": 11, "unit": "Unit 2", "slug": "Exp11_U2_Apply_Titanic_Dataset",
        "title": "apply() Summary Tables on Titanic Casualties Dataset",
        "aim": "To aggregate Titanic counts by Sex, Survived vs Sex, and Age vs Sex using apply().",
        "code": (
            "print(apply(Titanic, 2, sum))\n"
            "print(apply(Titanic, c(2, 4), sum))\n"
            "print(apply(Titanic, c(3, 2), sum))\n"
        ),
    },
    {
        "num": 12, "unit": "Unit 2", "slug": "Exp12_U2_Lapply_Sapply_Mapply_Tapply",
        "title": "lapply, sapply, mapply on mtcars & tapply on iris",
        "aim": "To find column minimums of mtcars via lapply/sapply/mapply and species means of iris via tapply().",
        "code": (
            "l <- lapply(mtcars, min); s <- sapply(mtcars, min); m <- mapply(min, mtcars)\n"
            "print(s); print(m); print(sapply(list(l, s, m), class))\n"
            "print(tapply(iris$Sepal.Length, iris$Species, mean))\n"
            "print(tapply(iris$Petal.Length, iris$Species, mean))\n"
        ),
    },
    {
        "num": 13, "unit": "Unit 2", "slug": "Exp13_U2_Vector_Recycling",
        "title": "Vector Recycling Rules in Arithmetic Operations",
        "aim": "To demonstrate R vector recycling behavior with equal-multiple and non-multiple vector lengths.",
        "code": (
            "suppressWarnings({\n"
            "  print(c(3,5,6,8) + c(3,3,3)); print(c(1,2,3,4,5,6) + c(1,3))\n"
            "  print(c(1,2,3,4,5) + c(1,3)); print(c(1,2,3) * c(0,3,6)); print(c(1,3,5) * c(2,4))\n"
            "})\n"
        ),
    },
    {
        "num": 14, "unit": "Unit 2", "slug": "Exp14_U2_Functions_And_Recursion",
        "title": "Temperature Conversion Functions & Recursive Binary Converter",
        "aim": "To implement Fahrenheit/Kelvin/Celsius functions and recursive decimal-to-binary conversion.",
        "code": (
            "k2c <- function(t) t - 273.15; f2k <- function(t) (t - 32)*(5/9) + 273.15; f2c <- function(t) k2c(f2k(t))\n"
            "cat('100F =', f2c(100), 'C\\n')\n"
            "to_bin <- function(n) { if (n > 1) to_bin(as.integer(n/2)); cat(n %% 2) }\n"
            "cat('52 in binary = '); to_bin(52); cat('\\n')\n"
        ),
    },
    # --- UNIT 3 (Exp 15-26) ---
    {
        "num": 15, "unit": "Unit 3", "slug": "Exp15_U3_Employee_DF_Structure_Slice",
        "title": "Employee Data Frame Creation, str() & Row/Column Slicing",
        "aim": "To create an employee data frame, inspect its structure, and extract specific rows and columns.",
        "code": (
            "emp <- data.frame(emp_id=1:5, emp_name=c('Ricky','Danish','Mini','Ryan','Gary'), salary=c(643.3,515.2,671.0,729.0,943.25), start_date=as.Date(c('2012-01-01','2013-09-23','2014-11-15','2014-05-11','2015-03-27')))\n"
            "str(emp); print(data.frame(emp$emp_name, emp$salary))\n"
            "print(emp[1:2,]); print(emp[c(3,5), c(2,4)])\n"
        ),
    },
    {
        "num": 16, "unit": "Unit 3", "slug": "Exp16_U3_Employee_DF_Expand",
        "title": "Expanding Employee Data Frame (Add Column & Add Rows)",
        "aim": "To add a 'dept' column and bind new employee rows using rbind().",
        "code": (
            "emp <- data.frame(emp_id=1:5, emp_name=c('Ricky','Danish','Mini','Ryan','Gary'), salary=c(643.3,515.2,671.0,729.0,943.25), start_date=as.Date(c('2012-01-01','2013-09-23','2014-11-15','2014-05-11','2015-03-27')))\n"
            "emp$dept <- c('IT','Operations','IT','HR','Finance')\n"
            "emp_new <- data.frame(emp_id=6:8, emp_name=c('Rasmi','Pranab','Tusar'), salary=c(578.0,722.5,632.8), start_date=as.Date(c('2013-05-21','2013-07-30','2014-06-17')), dept=c('IT','Operations','Finance'))\n"
            "print(rbind(emp, emp_new))\n"
        ),
    },
    {
        "num": 17, "unit": "Unit 3", "slug": "Exp17_U3_Cbind_Rbind_Merge_Movies",
        "title": "Data Reshaping with cbind(), rbind() & merge()",
        "aim": "To combine city/zipcode vectors with cbind/rbind and merge producers and movies datasets to 7x3.",
        "code": (
            "old <- data.frame(city=c('delhi','bangalore','chennai','mumbai'), zipcode=c(123456,789654,698748,456986))\n"
            "print(rbind(old, data.frame(city=c('punjab','kerala'), zipcode=c(456978,569875))))\n"
            "prod <- data.frame(surname=c('Spielberg','Scorsese','Hitchcock','Tarantino','Polanski'), nationality=c('US','US','UK','US','Poland'))\n"
            "mov <- data.frame(surname=c('Spielberg','Scorsese','Hitchcock','Hitchcock','Spielberg','Tarantino','Polanski'), title=c('Super 8','Taxi Driver','Psycho','North by Northwest','Catch Me If You Can','Reservoir Dogs','Chinatown'))\n"
            "m1 <- merge(prod, mov, by='surname'); print(m1); print(dim(m1))\n"
        ),
    },
    {
        "num": 18, "unit": "Unit 3", "slug": "Exp18_U3_Empty_DF_And_Exam_DF",
        "title": "Empty Data Frame & Exam Data Frame from Four Vectors",
        "aim": "To create an empty typed data frame and construct exam_data from four vectors.",
        "code": (
            "str(data.frame(Ints=integer(), Doubles=double(), Chars=character(), Logicals=logical(), Factors=factor()))\n"
            "ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))\n"
            "print(ex)\n"
        ),
    },
    {
        "num": 19, "unit": "Unit 3", "slug": "Exp19_U3_Exam_DF_Extraction",
        "title": "Extracting Specific Columns, First 2 Rows & Subsets",
        "aim": "To extract name/score columns, first two rows, and 3rd/5th rows with 1st/3rd columns from exam_data.",
        "code": (
            "ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))\n"
            "print(data.frame(ex$name, ex$score)); print(ex[1:2,]); print(ex[c(3,5), c(1,3)])\n"
        ),
    },
    {
        "num": 20, "unit": "Unit 3", "slug": "Exp20_U3_Exam_DF_Add_Col_And_Rows",
        "title": "Adding New Column ('country') & New Rows to exam_data",
        "aim": "To append a 'country' column and rbind two new student records (Robert, Sophia) to exam_data.",
        "code": (
            "ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))\n"
            "ex$country <- 'USA'\n"
            "ex <- rbind(ex, data.frame(name=c('Robert','Sophia'), score=c(10.5,9), attempts=c(1,3), qualify=c('yes','no'), country='USA'))\n"
            "print(ex)\n"
        ),
    },
    {
        "num": 21, "unit": "Unit 3", "slug": "Exp21_U3_Exam_DF_Drop_And_Sort",
        "title": "Dropping Columns/Rows & Multi-Column Sorting",
        "aim": "To drop columns by name, drop rows by index, and sort exam_data by name and score.",
        "code": (
            "ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))\n"
            "print(subset(ex, select=-c(name, qualify))[1:5,])\n"
            "print(ex[-c(2,4,6),][with(ex[-c(2,4,6),], order(name, score)),])\n"
        ),
    },
    {
        "num": 22, "unit": "Unit 3", "slug": "Exp22_U3_DataFrame_Joins",
        "title": "Left, Right, Full Outer & Cross Joins on Data Frames",
        "aim": "To perform Left, Right, Full Outer, and Cross joins between two data frames using merge().",
        "code": (
            "df1 <- data.frame(numid=c(12,14,10,11)); df2 <- data.frame(numid=c(13,15,11,12))\n"
            "print(merge(df1, df2, by='numid', all.x=TRUE)); print(merge(df1, df2, by='numid', all.y=TRUE))\n"
            "print(merge(df1, df2, by='numid', all=TRUE)); print(merge(df1, df2, by=NULL))\n"
        ),
    },
    {
        "num": 23, "unit": "Unit 3", "slug": "Exp23_U3_Replace_NA_And_Rename_Cols",
        "title": "Replacing NA Values with 3 & Renaming Multiple Columns",
        "aim": "To replace missing NA values with 3 and rename 'name' and 'score' columns in exam_data.",
        "code": (
            "ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily'), score=c(12.5,9,16.5,12,9), attempts=c(1,NA,2,NA,2), qualify=c('yes','no','yes','no','no'))\n"
            "ex[is.na(ex)] <- 3; colnames(ex)[1:2] <- c('student_name', 'avg_score')\n"
            "print(ex)\n"
        ),
    },
    {
        "num": 24, "unit": "Unit 3", "slug": "Exp24_U3_Random_Sample_And_Reorder",
        "title": "Random Row Sampling & Reordering Data Frame Columns",
        "aim": "To select 3 random rows using sample() and reorder columns by name.",
        "code": (
            "ex <- data.frame(name=c('Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'), score=c(12.5,9,16.5,12,9,20,14.5,13.5,8,19), attempts=c(1,3,2,3,2,3,1,1,2,1), qualify=c('yes','no','yes','no','no','yes','yes','no','no','yes'))\n"
            "set.seed(1); print(ex[sample(nrow(ex), 3),])\n"
            "print(head(ex[c('name','attempts','score','qualify')], 5))\n"
        ),
    },
    {
        "num": 25, "unit": "Unit 3", "slug": "Exp25_U3_SetOps_And_File_Save_Load",
        "title": "Set Operations (setdiff, intersect, union) & .rda File I/O",
        "aim": "To compare vectors via setdiff/intersect/union and save/load a data frame to data.rda.",
        "code": (
            "a <- c('a','b','c','d','e'); b <- c('d','e','f','g')\n"
            "print(setdiff(a, b)); print(intersect(a, b)); print(union(a, b))\n"
            "df <- data.frame(a=1:3, b=4:6); save(df, file='data.rda'); load('data.rda')\n"
            "print(file.info('data.rda')[, c('size', 'isdir')])\n"
        ),
    },
    {
        "num": 26, "unit": "Unit 3", "slug": "Exp26_U3_NA_Count_Duplicates_Airquality",
        "title": "Counting NAs, Unique/Duplicated Rows & Airquality Dataset",
        "aim": "To count NA values, detect duplicates/unique rows, and sort/drop columns in airquality.",
        "code": (
            "cat('NA count =', sum(is.na(c(1, NA, 2, NA, 2, NA, 1, NA, 2, 1))), '\\n')\n"
            "ab <- data.frame(a=c(10,20,10,10,40,50,20,30), b=c(10,30,10,20,0,50,30,30))\n"
            "print(duplicated(ab)); print(unique(ab))\n"
            "aq <- airquality; aq[, c('Solar.R','Wind')] <- NULL; print(head(aq[order(aq[,1]),], 6))\n"
        ),
    },
    # --- UNIT 4 (Exp 27-33) ---
    {
        "num": 27, "unit": "Unit 4", "slug": "Exp27_U4_Mean_WeightedMean_Median_Mode",
        "title": "Central Tendency: Mean, Weighted Mean, Median & Mode",
        "aim": "To calculate arithmetic mean, weighted mean, median, and mode on given datasets.",
        "code": (
            "cat('Mean =', mean(c(90,50,70,80,70,60,20,30,80,90,20)), '\\n')\n"
            "cat('Weighted Mean =', weighted.mean(c(4,6,8,10,12), c(8,25,45,18,4)), '\\n')\n"
            "cat('Median =', median(c(13,15,16,16,19,20,20,21,22,22,25,25,25,25,30,33,33,35,35,35,35,36,40,45,46,52,70)), '\\n')\n"
            "sc <- c(8,5,8,5,7,6,7,7,5,7,5,5,6,6,9,8,9,7,9,9,6,8,6,6,7); u <- unique(sc)\n"
            "cat('Mode =', u[which.max(tabulate(match(sc, u)))], '\\n')\n"
        ),
    },
    {
        "num": 28, "unit": "Unit 4", "slug": "Exp28_U4_Standard_Deviation_And_Variance",
        "title": "Standard Deviation & Variance of Age and %Fat",
        "aim": "To compute sample standard deviation and variance for the 18-adult age and body-fat dataset.",
        "code": (
            "age <- c(23,23,27,27,39,41,47,49,50,52,54,54,56,57,58,58,60,61)\n"
            "fat <- c(9.5,26.5,7.8,17.8,31.4,25.9,27.4,27.2,31.2,34.6,42.5,28.8,33.4,30.2,34.1,32.9,41.2,35.7)\n"
            "cat('SD(age)=', sd(age), '| SD(fat)=', sd(fat), '\\n')\n"
            "cat('Var(age)=', var(age), '| Var(fat)=', var(fat), '\\n')\n"
        ),
    },
    {
        "num": 29, "unit": "Unit 4", "slug": "Exp29_U4_Quartiles_And_IQR",
        "title": "Dispersion Metrics: Quartiles (Q1, Q3) & Interquartile Range",
        "aim": "To compute Q1, Q3, and IQR for the sorted age distribution.",
        "code": (
            "age <- c(13,15,16,16,19,20,20,21,22,22,25,25,25,25,30,33,33,35,35,35,35,36,40,45,46,52,70)\n"
            "print(quantile(age, c(0.25, 0.75)))\n"
            "cat('IQR =', IQR(age), '\\n')\n"
        ),
    },
    {
        "num": 30, "unit": "Unit 4", "slug": "Exp30_U4_Travel_Time_Skewness_Kurtosis",
        "title": "Skewness, Kurtosis & Histogram of Commute Travel Time",
        "aim": "To analyze travel time distribution using skewness, kurtosis, and a histogram plot.",
        "code": (
            "t <- c(46.45,34.34,30,56,12,44.67,43,36.45,48,35.67,37.23,32.7,39.20,40.01,45.02,34.12,33.19)\n"
            "cat('Skewness =', mean((t-mean(t))^3)/sd(t)^3, '| Kurtosis =', mean((t-mean(t))^4)/sd(t)^4 - 3, '\\n')\n"
            "png('travel_hist.png', width=650, height=500); hist(t, col='steelblue', main='Travel Time Histogram', xlab='Time (min)'); dev.off()\n"
        ),
    },
    {
        "num": 31, "unit": "Unit 4", "slug": "Exp31_U4_Normal_Distribution_Skew_Kurt",
        "title": "Normal Distribution (n=5000) Skewness, Kurtosis & Density Plot",
        "aim": "To generate 5000 normal variates (mean=70, sd=7.2), compute skewness/kurtosis, and plot density histogram.",
        "code": (
            "set.seed(42); s <- rnorm(5000, mean=70, sd=7.2)\n"
            "cat('Skewness =', mean((s-mean(s))^3)/sd(s)^3, '| Kurtosis =', mean((s-mean(s))^4)/sd(s)^4 - 3, '\\n')\n"
            "png('normal_hist.png', width=650, height=500); hist(s, freq=FALSE, col='tomato', main='Normal Sample (n=5000, mu=70, sd=7.2)', xlab='Value'); dev.off()\n"
        ),
    },
    {
        "num": 32, "unit": "Unit 4", "slug": "Exp32_U4_Crosstab_Contingency_Tables",
        "title": "Contingency Crosstabulation on Survey Dataset",
        "aim": "To construct single, two-way, and multi-dimensional contingency tables on the 177-row Survey dataset.",
        "code": (
            "set.seed(10); S <- data.frame(age=sample(c('0-15','16-29','30-44','65+'),177,T), sex=sample(c('Male','Female'),177,T), country=sample(c('Scotland','Wales','N. Ireland'),177,T), Health=sample(c('Good','Average','Poor'),177,T))\n"
            "print(table(S$sex)); print(addmargins(table(S$country, S$Health)))\n"
            "print(addmargins(table(S$age, S$Health)))\n"
        ),
    },
    {
        "num": 33, "unit": "Unit 4", "slug": "Exp33_U4_Covariance_And_Correlation",
        "title": "Sample Covariance & Correlation Matrix (Photograph Preference)",
        "aim": "To compute sample covariance and correlation between preferences B and C and across the full matrix.",
        "code": (
            "ph <- data.frame(A=c(18,2,20), B=c(22,28,10), C=c(20,40,40))\n"
            "cat('cov(B,C)=', cov(ph$B, ph$C), '| cor(B,C)=', cor(ph$B, ph$C), '\\n')\n"
            "print(cov(ph)); print(cor(ph))\n"
        ),
    },
    # --- UNIT 5 (Exp 34-40) ---
    {
        "num": 34, "unit": "Unit 5", "slug": "Exp34_U5_Boxplot_Mtcars_MPG_Cyl",
        "title": "Boxplot Visualization: mpg vs cyl (mtcars)",
        "aim": "To plot a boxplot showing the relationship between miles per gallon (mpg) and cylinders (cyl).",
        "code": (
            "print(head(mtcars[, c('mpg','cyl')]))\n"
            "png('boxplot.png', width=650, height=500)\n"
            "boxplot(mpg ~ cyl, data=mtcars, xlab='Number of Cylinders', ylab='Miles Per Gallon', main='Mileage Data', col=c('skyblue','lightgreen','salmon'))\n"
            "dev.off(); cat('Generated boxplot.png\\n')\n"
        ),
    },
    {
        "num": 35, "unit": "Unit 5", "slug": "Exp35_U5_Stacked_Barplot_Mtcars",
        "title": "Stacked Barplot: Car Distribution by Gears and VS",
        "aim": "To create a stacked barplot with colors and legend for mtcars gears and vs.",
        "code": (
            "counts <- table(mtcars$vs, mtcars$gear); print(counts)\n"
            "png('stacked_barplot.png', width=650, height=500)\n"
            "barplot(counts, main='Car Distribution by Gears and VS', xlab='Number of Gears', col=c('darkblue','red'), legend=rownames(counts))\n"
            "dev.off(); cat('Generated stacked_barplot.png\\n')\n"
        ),
    },
    {
        "num": 36, "unit": "Unit 5", "slug": "Exp36_U5_Grouped_Barplot_Mtcars",
        "title": "Grouped Barplot: Car Distribution by Gears and VS",
        "aim": "To create a side-by-side grouped barplot with colors and legend for mtcars gears and vs.",
        "code": (
            "counts <- table(mtcars$vs, mtcars$gear); print(counts)\n"
            "png('grouped_barplot.png', width=650, height=500)\n"
            "barplot(counts, main='Car Distribution by Gears and VS (Grouped)', xlab='Number of Gears', col=c('darkblue','red'), legend=rownames(counts), beside=TRUE)\n"
            "dev.off(); cat('Generated grouped_barplot.png\\n')\n"
        ),
    },
    {
        "num": 37, "unit": "Unit 5", "slug": "Exp37_U5_Histogram_AirPassengers",
        "title": "Custom-Binned Histogram for AirPassengers Dataset",
        "aim": "To plot a histogram for AirPassengers starting at 100 with 150-wide bins from 200 to 700.",
        "code": (
            "png('histogram_airpassengers.png', width=650, height=500)\n"
            "hist(AirPassengers, main='Histogram for Air Passengers', xlab='Passengers', border='blue', col='green', las=1, breaks=c(100, seq(200, 700, 150)))\n"
            "dev.off(); cat('Generated histogram_airpassengers.png\\n')\n"
        ),
    },
    {
        "num": 38, "unit": "Unit 5", "slug": "Exp38_U5_PieChart_PoliticalKnowledge",
        "title": "Pie Chart for Political Knowledge Dataset",
        "aim": "To generate a labeled color pie chart for the Political Knowledge dataset.",
        "code": (
            "pk <- data.frame(country=c('Denmark','Finland','UK','US'), score=c(32,27,25,16)); print(pk)\n"
            "png('pie_chart.png', width=650, height=500)\n"
            "pie(pk$score, labels=paste0(pk$country,' (',pk$score,'%)'), col=rainbow(4), main='Political Knowledge by Country')\n"
            "dev.off(); cat('Generated pie_chart.png\\n')\n"
        ),
    },
    {
        "num": 39, "unit": "Unit 5", "slug": "Exp39_U5_LineChart_Mtcars",
        "title": "Multiple Line Chart (mpg vs qsec in mtcars)",
        "aim": "To plot multiple lines (mpg and qsec) on a single chart using plot() and lines().",
        "code": (
            "png('line_chart_mtcars.png', width=650, height=500)\n"
            "plot(mtcars$mpg, type='o', col='red', xlab='Car Index', ylab='Value', main='Line Chart: mpg vs qsec', ylim=c(10,36))\n"
            "lines(mtcars$qsec, type='o', col='green'); legend('topright', c('mpg','qsec'), col=c('red','green'), lty=1, pch=1)\n"
            "dev.off(); cat('Generated line_chart_mtcars.png\\n')\n"
        ),
    },
    {
        "num": 40, "unit": "Unit 5", "slug": "Exp40_U5_Linear_And_Multiple_Regression",
        "title": "Simple Linear Regression (water) & Multiple Regression (delivery)",
        "aim": "To fit linear regression on water (mortality ~ hardness) and multiple regression on delivery (delTime ~ n.prod + distance).",
        "code": (
            "w <- data.frame(mortality=c(1247,1668,1466,1800,1609,1558,1807,1299,1637,1359,1392,1755,1519,1307,1254,1491,1555,1428,1318,1260), hardness=c(105,17,5,14,18,10,15,78,13,84,73,12,21,78,96,20,39,39,122,21))\n"
            "rel <- lm(mortality ~ hardness, data=w); print(coef(rel)); print(predict(rel, data.frame(hardness=c(54,88))))\n"
            "png('linear_regression_water.png', width=650, height=500); plot(w$hardness, w$mortality, col='blue', pch=16, main='Mortality vs Hardness', xlab='Hardness', ylab='Mortality'); abline(rel, col='red', lwd=2); dev.off()\n"
            "del <- data.frame(n.prod=c(7,3,3,4,6,7,2,7,30,5,16,10), distance=c(560,220,340,80,150,330,110,210,1460,605,688,215), delTime=c(16.68,11.50,12.03,14.88,13.75,18.11,8.00,17.83,79.24,21.50,40.33,21.00))\n"
            "m <- lm(delTime ~ n.prod + distance, data=del); print(coef(m)); cat('Pred delTime(9,450)=', predict(m, data.frame(n.prod=9, distance=450)), '\\n')\n"
        ),
    },
]


def render_terminal_screenshot(title, output_text, out_png_path):
    lines = [line.rstrip() for line in output_text.split('\n')]
    if not lines or all(not l for l in lines):
        lines = ["[Executed successfully]"]

    padding, header_height, font_size, line_spacing, char_width = 24, 42, 13, 5, 7.9
    line_height = font_size + line_spacing
    max_len = max(len(l) for l in lines) if lines else 60
    img_width = max(860, min(1400, int(max_len * char_width) + padding * 2))
    img_height = header_height + (len(lines) * line_height) + padding * 2

    img = Image.new("RGB", (img_width, img_height), "#0d1117")
    draw = ImageDraw.Draw(img)
    draw.rectangle([(0, 0), (img_width, header_height)], fill="#161b22")
    draw.line([(0, header_height), (img_width, header_height)], fill="#30363d", width=1)
    draw.ellipse([(14, 15), (26, 27)], fill="#ff5f56")
    draw.ellipse([(34, 15), (46, 27)], fill="#ffbd2e")
    draw.ellipse([(54, 15), (66, 27)], fill="#27c93f")

    try:
        font = ImageFont.truetype("/System/Library/Fonts/SFNSMono.ttf", font_size)
        title_font = ImageFont.truetype("/System/Library/Fonts/SFNSMono.ttf", 12)
    except Exception:
        font = ImageFont.load_default()
        title_font = font

    draw.text((80, 14), f"Rscript - {title}"[:85], fill="#8b949e", font=title_font)
    y = header_height + padding
    for line in lines:
        if line.startswith("$ "):
            color = "#d29922"
        elif line.startswith("[1]") or line.startswith("Call:") or line.startswith("Coefficients:"):
            color = "#79c0ff"
        elif "Generated" in line or "Pred" in line or "Mean" in line or "Median" in line or "Skewness" in line:
            color = "#3fb950"
        else:
            color = "#c9d1d9"
        draw.text((padding, y), line, fill=color, font=font)
        y += line_height

    img.save(out_png_path, "PNG", dpi=(300, 300))


def set_cell_bg(cell, hex_color):
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>'))


def build_all():
    os.makedirs(OUTPUT_SS_DIR, exist_ok=True)
    results = []

    for exp in EXPERIMENTS:
        num = exp["num"]
        slug = exp["slug"]
        exp_dir = os.path.join(REPO_ROOT, slug)
        os.makedirs(exp_dir, exist_ok=True)

        r_file = f"exp{num:02d}.R"
        r_path = os.path.join(exp_dir, r_file)
        with open(r_path, "w", encoding="utf-8") as f:
            f.write(exp["code"])

        proc = subprocess.run(["Rscript", r_file], cwd=exp_dir, capture_output=True, text=True, timeout=30)
        if proc.returncode != 0:
            raise RuntimeError(f"Rscript failed for {r_file}:\n{proc.stderr}")

        full_output = f"$ Rscript {r_file}\n{proc.stdout.strip()}\n"
        with open(os.path.join(exp_dir, "output.txt"), "w", encoding="utf-8") as f:
            f.write(full_output)

        ss_local = os.path.join(exp_dir, "output_screenshot.png")
        ss_central = os.path.join(OUTPUT_SS_DIR, f"exp{num:02d}_output.png")
        render_terminal_screenshot(f"Exp {num:02d}: {exp['title']}", full_output, ss_local)
        shutil.copyfile(ss_local, ss_central)

        plot_pngs = sorted([p for p in glob.glob(os.path.join(exp_dir, "*.png")) if os.path.basename(p) != "output_screenshot.png"])
        for p in plot_pngs:
            shutil.copyfile(p, os.path.join(OUTPUT_SS_DIR, f"exp{num:02d}_{os.path.basename(p)}"))

        plot_md = "\n".join([f"![Plot]({os.path.basename(p)})" for p in plot_pngs])
        readme_md = f"""# Experiment {num:02d} ({exp['unit']}): {exp['title']}

**Course:** CSA1612 - Data Warehousing and Data Mining (R Programming)  
**Student:** Rakul K (`192525143`) | Saveetha School of Engineering, SIMATS  

## Aim
{exp['aim']}

## R Source Code (`{r_file}`)
```r
{exp['code'].strip()}
```

## Execution Output
```text
{full_output.strip()}
```

## Output Screenshot
![Terminal Output](output_screenshot.png)
{plot_md}
"""
        with open(os.path.join(exp_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(readme_md)

        results.append({**exp, "r_file": r_file, "output": full_output, "ss_local": ss_local, "plot_pngs": plot_pngs})
        print(f"[+] Exp {num:02d} ({exp['unit']}): {exp['title']} -> PASSED ({len(exp['code'].strip().splitlines())} lines)")

    # Master README.md
    rows = []
    for r in results:
        rows.append(
            f"| {r['num']:02d} | {r['unit']} | [{r['title']}](./{r['slug']}) | "
            f"[`{r['r_file']}`](./{r['slug']}/{r['r_file']}) | "
            f"[Screenshot](./output_ss/exp{r['num']:02d}_output.png) |"
        )
    master_readme = f"""# CSA1612 - Data Warehousing and Data Mining (40 R Programming Lab Experiments)

**Student Name:** Rakul K  
**Register Number:** 192525143  
**Institution:** Saveetha School of Engineering, SIMATS  

## Lab Experiments Index (Experiments 01 to 40 — Units 1 to 5)

| # | Unit | Experiment Title | Source Code | Screenshot |
|---|---|---|---|---|
{chr(10).join(rows)}

## Run All 40 Experiments
```bash
chmod +x run_all.sh
./run_all.sh
```
"""
    with open(os.path.join(REPO_ROOT, "README.md"), "w", encoding="utf-8") as f:
        f.write(master_readme)

    # run_all.sh
    run_all = """#!/usr/bin/env bash
set -e
for d in Exp*/; do
    f=$(find "$d" -maxdepth 1 -name "*.R" | head -n 1)
    echo "Running $f..."
    (cd "$d" && Rscript "$(basename "$f")" > /dev/null)
done
echo "All 40 R experiments passed!"
"""
    run_all_path = os.path.join(REPO_ROOT, "run_all.sh")
    with open(run_all_path, "w", encoding="utf-8") as f:
        f.write(run_all)
    os.chmod(run_all_path, 0o755)

    # Comprehensive Word Report (.docx)
    doc = Document()
    for sec in doc.sections:
        sec.top_margin = Inches(0.8)
        sec.bottom_margin = Inches(0.8)
        sec.left_margin = Inches(0.85)
        sec.right_margin = Inches(0.85)

    p1 = doc.add_paragraph(); p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p1.add_run("\n\nSAVEETHA SCHOOL OF ENGINEERING\nSAVEETHA INSTITUTE OF MEDICAL AND TECHNICAL SCIENCES (SIMATS)\n")
    r1.bold = True; r1.font.size = Pt(16); r1.font.color.rgb = RGBColor(0, 51, 102)

    p2 = doc.add_paragraph(); p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run("DEPARTMENT OF COMPUTER SCIENCE AND ENGINEERING\n\n")
    r2.bold = True; r2.font.size = Pt(13); r2.font.color.rgb = RGBColor(90, 90, 90)

    p3 = doc.add_paragraph(); p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r3 = p3.add_run("CSA1612 - DATA WAREHOUSING AND DATA MINING\nR PROGRAMMING LABORATORY RECORD (EXPERIMENTS 01 TO 40)\n\n")
    r3.bold = True; r3.font.size = Pt(18); r3.font.color.rgb = RGBColor(0, 51, 102)

    p4 = doc.add_paragraph(); p4.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r4 = p4.add_run("STUDENT NAME: RAKUL K\nREGISTER NUMBER: 192525143\nDEGREE: B.TECH (CSE)\nACADEMIC YEAR: 2026 - 2027\n")
    r4.bold = True; r4.font.size = Pt(12)
    doc.add_page_break()

    doc.add_heading("Index of Laboratory Experiments (01 - 40)", level=1)
    toc = doc.add_table(rows=1, cols=4); toc.alignment = WD_TABLE_ALIGNMENT.CENTER
    for idx, htxt in enumerate(["Exp #", "Unit", "Experiment Title", "Lines of Code"]):
        c = toc.rows[0].cells[idx]; c.text = htxt; set_cell_bg(c, "003366")
        for p in c.paragraphs:
            for rn in p.runs:
                rn.bold = True; rn.font.color.rgb = RGBColor(255,255,255); rn.font.size = Pt(9.5)
    for r in results:
        row = toc.add_row().cells
        row[0].text = f"{r['num']:02d}"; row[1].text = r["unit"]; row[2].text = r["title"]
        row[3].text = f"{len(r['code'].strip().splitlines())} lines"
        for c in row:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                for rn in p.runs: rn.font.size = Pt(9)
    doc.add_page_break()

    for r in results:
        doc.add_heading(f"Experiment {r['num']:02d} ({r['unit']}): {r['title']}", level=1)
        mt = doc.add_table(rows=1, cols=2); mt.alignment = WD_TABLE_ALIGNMENT.CENTER
        mt.rows[0].cells[0].text = f"Course: CSA1612 - Data Warehousing & Data Mining ({r['unit']})"
        mt.rows[0].cells[1].text = "Student: Rakul K (192525143)"
        for c in mt.rows[0].cells:
            set_cell_bg(c, "F0F4F8")
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                for rn in p.runs: rn.font.size = Pt(9)

        doc.add_heading("1. Aim", level=2)
        doc.add_paragraph(r["aim"]).paragraph_format.space_after = Pt(4)

        doc.add_heading(f"2. R Source Code ({r['r_file']} — {len(r['code'].strip().splitlines())} lines)", level=2)
        pc = doc.add_paragraph()
        rc = pc.add_run(r["code"].strip())
        rc.font.name = "Courier New"; rc.font.size = Pt(8.5)
        pc.paragraph_format.space_after = Pt(4)

        doc.add_heading("3. Execution Output", level=2)
        po = doc.add_paragraph()
        ro = po.add_run(r["output"].strip())
        ro.font.name = "Courier New"; ro.font.size = Pt(8)
        po.paragraph_format.space_after = Pt(4)

        doc.add_heading("4. Terminal Output Screenshot", level=2)
        doc.add_picture(r["ss_local"], width=Inches(6.2))

        for p_png in r["plot_pngs"]:
            doc.add_heading(f"5. Generated Plot ({os.path.basename(p_png)})", level=2)
            doc.add_picture(p_png, width=Inches(5.2))

        doc.add_page_break()

    docx_repo = os.path.join(REPO_ROOT, "CSA1612_DWDM_Lab_Report_192525143.docx")
    docx_dl = "/Users/raul_levi/Downloads/CSA1612_DWDM_Lab_Report_192525143.docx"
    doc.save(docx_repo)
    shutil.copyfile(docx_repo, docx_dl)
    print(f"\n40-Experiment Report saved to:\n  - {docx_repo}\n  - {docx_dl}")


if __name__ == "__main__":
    build_all()
