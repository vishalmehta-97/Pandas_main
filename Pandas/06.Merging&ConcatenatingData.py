import pandas as pd

'''ADDING AND REMOVING COLUMN'''

bios=pd.read_csv("./Data/bios.csv")
print(bios.head())

nocs=pd.read_csv("./Data/noc_regions.csv")
print(nocs.head())

# THERE ARE THESE TWO DATA'S SO THEY HAVE SOME COMMON THINGS SO WE GONNA MERGE THEM
bios_neww=pd.merge(bios,nocs,left_on="born_country",right_on="NOC",how="left",suffixes=["bios","noc_df"])   # if you have duplicate columns in the dataframes so you can use suffixes to change their name or add suffix
print(bios_neww.head())

bios_neww.rename(columns={'region':'born_country_full'},inplace=True)    # inplace we use to do things permnently
print(bios_neww.head())


print(bios_neww[bios_neww["NOCbios"]!= bios_neww["born_country_full"]][["name","NOCbios","born_country_full"]])

## TRYING TO FILTER ALL THE PLAYERS FROM A SPCIFIC BORN_COUNTRY

usa=bios[bios['born_country']=="USA"].copy()
gbr=bios[bios['born_country']=="GBR"].copy()
print(usa.head())
print(usa.tail())
print(gbr.head())
print(gbr.tail())

## WE CAN ALSO MAKE A DATA FRAME FOR ONLY THOSE PLAYERS WHO'S BORN_COUNTRY ARE "USA","GBR" BY CONCATENATING (ONE ON TOP OF THE OTHER)

new_df=pd.concat([usa,gbr])[["name","born_country"]]
print(new_df)

'''IN NEW DATASET'''

result=pd.read_parquet('./ Data/results.parquet')
print(result.head())

combined_df=pd.merge(result,bios, on="athlete_id",how="left")
print(combined_df.head())


