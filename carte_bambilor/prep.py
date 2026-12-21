import geopandas as gpd, pandas as pd, shapely
def load(p):
    df=pd.read_parquet(p); df['name']=df['names'].apply(lambda n:n['primary'])
    return gpd.GeoDataFrame(df.drop(columns=['names']), geometry=gpd.GeoSeries.from_wkb(df['geometry']), crs=4326)
d=load('data/dakar.parquet'); s=load('data/senegal.parquet')
dep=d[d.subtype=='county'].copy()
dep['departement']=dep.name.str.replace('Département de ','')
bam=d[d.name=='Commune de Bambylor'].copy(); bam['commune']='Bambilor'
reg=d[d.subtype=='region'].copy()
U=32628
for g in (dep,bam): g.to_crs(U,inplace=True)
print(dep[['departement']].assign(km2=dep.area/1e6, valid=dep.is_valid))
print('Bambilor km2', bam.area.iloc[0]/1e6, 'valid', bam.is_valid.iloc[0])
ruf=dep[dep.departement=='Rufisque'].geometry.iloc[0]
print('part dans Rufisque', bam.geometry.iloc[0].intersection(ruf).area/bam.area.iloc[0])
out='/home/user/Ndiaye/carte_bambilor/donnees_bambilor.gpkg'
import os; os.makedirs(os.path.dirname(out),exist_ok=True)
dep[['departement','id','geometry']].to_file(out,layer='departements_dakar',driver='GPKG')
bam[['commune','id','geometry']].to_file(out,layer='commune_bambilor',driver='GPKG')
reg.to_crs(U)[['name','id','geometry']].to_file(out,layer='region_dakar',driver='GPKG')
s.to_crs(U)[['name','subtype','country','geometry']].to_file(out,layer='senegal_et_voisins',driver='GPKG')
print('ok')
