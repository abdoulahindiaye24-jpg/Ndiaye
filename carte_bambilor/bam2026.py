import geopandas as gpd, pandas as pd
df=pd.read_parquet('data/dakar.parquet'); df['name']=df['names'].apply(lambda n:n['primary'])
g=gpd.GeoDataFrame(df.drop(columns=['names']),geometry=gpd.GeoSeries.from_wkb(df['geometry']),crs=4326).to_crs(32628)
G='/home/user/Ndiaye/carte_bambilor/donnees_bambilor.gpkg'
b=g[g.name=='Commune de Bambylor']
gpd.GeoDataFrame({'commune':['Bambilor'],'id':b.id.values},geometry=b.geometry.values,crs=32628).to_file(G,layer='commune_bambilor',driver='GPKG',mode='w')
c=g[g.subtype=='locality'].copy(); c['commune']=c.name
c[['commune','id','geometry']].to_file(G,layer='communes',driver='GPKG',mode='w')
s=g[g.name=='Commune de Sangalkam']
gpd.GeoDataFrame({'commune':['Sangalkam']},geometry=s.geometry.values,crs=32628).to_file(G,layer='commune_sangalkam',driver='GPKG',mode='w')
