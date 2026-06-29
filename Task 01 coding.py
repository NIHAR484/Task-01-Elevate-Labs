# first i install pandas

import pandas as pd

df = pd.read_csv("data/netflix_titles.csv")

print ( "____________________________________________________________________________" )            #for looking saperat in terminal

print ( "\nshape:" , df.shape )

print ( "____________________________________________________________________________" )            #for looking saperat in terminal

print ( "\nfirst 5 rows:" )
print ( df.head() )

print ( "____________________________________________________________________________" )            #for looking saperat in terminal

print ( "\ncolumns:" )
print ( df.columns )

print ( "____________________________________________________________________________" )            #for looking saperat in terminal

print ( "\nmissing values : " )
print ( df.isnull().sum() )

print ( "____________________________________________________________________________" )            #for looking saperat in terminal

print ( "\nduplicate rows:" )
print ( df.duplicated ().sum () )

print ( "____________________________________________________________________________" )            #for looking saperat in terminal
df=df.drop_duplicates ()

print ( "\nshape after removing duplicates:", df.shape ) 

print ( "____________________________________________________________________________" )             #for looking saperat in terminal

#colum names
print("\nColumn names:")
print(df.columns)

print ( "____________________________________________________________________________" )            #for looking saperat in terminal

#no of movie and tv shows
print("\nContent type count:")              
print(df["type"].value_counts())

print ( "____________________________________________________________________________" )             #for looking saperat in terminal

#top countries
print("\nTop 10 countries:")                            
print(df["country"].value_counts().head(10))

print ( "____________________________________________________________________________" )             #for looking saperat in terminal

#most release year
print("\nTop 10 release years:")                              
print(df["release_year"].value_counts().head(10))         

print ( "____________________________________________________________________________" )             #for looking saperat in terminal



print("\nFINAL SUMMARY")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

print("Most Common Type:", df["type"].mode()[0])

print("Most Common Country:", df["country"].mode()[0])




import matplotlib.pyplot as plt

df["type"].value_counts().plot(kind="bar")
plt.title("Netflix Content Type Distribution")
plt.xlabel("Type")
plt.ylabel("Count")
plt.show() 


