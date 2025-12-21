import pandas as pd

bio=pd.read_csv('./Data/bios.csv')
print(bio.head())

'''NOW WE'LL MAKE A COPY OF THIS AND WILL DO ALL THE OPS THERE'''

bios=bio.copy()
print(bios)


bios["first_name"]=bios["name"].str.split(" ").str[0]
print(bios.query('first_name =="Keith"'))


print(bios.info())

bios["born_date_time"]=pd.to_datetime (bios["born_date"],errors="coerce")#format="%Y-%m-%d" but different type of percentage symbols   ## if we are getting errors so we can use errors="corerce" so that we not get any error and also we can use format to change the format type of date
print(bios)
# after doing this there is no change in the new column but when when we see the info its dtype changes to datetime
print(bios.info())

## now we have created the new column of born_year which just shows the year
bios["born_year"]=bios["born_date_time"].dt.year

print(bios[["name","born_year"]])


bios.to_csv("./Data/bios_new.csv",index=False)



'''Adding some custom column '''

## in this clm we going to classify players according their hight to short,average,tall
# apply() method
bios["height_catogory"]=bios["height_cm"].apply(lambda x: "Short" if x<165 else "Average" if x<185 else "Tall")

print(bios)


## In this we'll catogories athletes to lightweight , Middleweight and heavyweight

def catogries_athletes(row) :
    if row["height_cm"]<175 or row["weight_kg"]<70:
        return "lightweight"
    elif row["height_cm"]<185 or row["weight_kg"]<80:
        return "Middleweight"
    else:
        return "Heavyweight"
    
bios["Catogory"]=bios.apply(catogries_athletes,axis=1) #1is rows, o for clm
print(bios.head())