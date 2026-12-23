import geopandas as gpd, pandas as pd
df=pd.read_parquet('data/dakar.parquet'); df['name']=df['names'].apply(lambda n:n['primary'])
g=gpd.GeoDataFrame(df.drop(columns=['names']),geometry=gpd.GeoSeries.from_wkb(df['geometry']),crs=4326).to_crs(32628)
u=g[g.name.isin(['Commune de Bambylor','Commune de Sangalkam'])].dissolve()
u['geometry']=u.buffer(0)
bam=gpd.GeoDataFrame({'commune':['Bambilor'],'id':['bambylor+sangalkam']},geometry=u.geometry.values,crs=32628)
G='/home/user/Ndiaye/carte_bambilor/donnees_bambilor.gpkg'
bam.to_file(G,layer='commune_bambilor',driver='GPKG',mode='w')
dep=gpd.read_file(G,layer='departements_dakar'); ruf=dep[dep.departement=='Rufisque'].geometry.iloc[0]
print('km2',bam.area.iloc[0]/1e6,'dans Rufisque',bam.geometry.iloc[0].intersection(ruf).area/bam.area.iloc[0], bam.is_valid.iloc[0])
