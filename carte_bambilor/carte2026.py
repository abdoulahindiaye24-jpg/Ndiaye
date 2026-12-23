import geopandas as gpd, matplotlib.pyplot as plt, matplotlib.patches as mp, numpy as np
from matplotlib.patches import FancyArrow, Rectangle
G='/home/user/Ndiaye/carte_bambilor/donnees_bambilor.gpkg'
dep=gpd.read_file(G,layer='departements_dakar'); bam=gpd.read_file(G,layer='commune_bambilor')
sv=gpd.read_file(G,layer='senegal_et_voisins'); com=gpd.read_file(G,layer='communes'); sang=gpd.read_file(G,layer='commune_sangalkam')
pays=sv[sv.subtype=='country']; regsn=sv[(sv.subtype=='region')&(sv.country=='SN')]
COL={'Dakar':'#E8A5B8','Guédiawaye':'#9EC3E0','Pikine':'#A9D3C8','Keur Massar':'#F2D29B','Rufisque':'#C3B5E3'}
BAM='#E8743B'; DARK='#1F2430'; SEA='#EAF2F8'
plt.rcParams['font.family']='DejaVu Sans'
fig=plt.figure(figsize=(16.5,11.7),dpi=100); fig.patch.set_facecolor('white')
# bandeau titre
ax=fig.add_axes([0.03,0.88,0.94,0.10]); ax.set_axis_off(); ax.add_patch(Rectangle((0,0),1,1,color=DARK,transform=ax.transAxes))
ax.text(0.5,0.64,'DÉPARTEMENTS DE LA RÉGION DE DAKAR',color='white',ha='center',va='center',fontsize=24,weight='bold')
ax.text(0.5,0.27,'Découpage administratif en vigueur (2026) · focus sur la commune de Bambilor',color='#D8DCE6',ha='center',va='center',fontsize=14)
ax.text(0.99,0.1,'SÉNÉGAL | ÉDITION 2026',color=BAM,ha='right',va='bottom',fontsize=9,weight='bold')
# carte principale
m=fig.add_axes([0.30,0.13,0.67,0.71]); m.set_facecolor(SEA)
for _,r in dep.iterrows(): gpd.GeoSeries([r.geometry]).plot(ax=m,color=COL[r.departement],edgecolor='white',linewidth=1.2)
com.clip(dep.union_all()).boundary.plot(ax=m,color='white',linewidth=0.5,alpha=0.9)
dep.boundary.plot(ax=m,color='#5A5F6E',linewidth=0.9)
sang.plot(ax=m,facecolor='none',edgecolor='#7A2E0B',linewidth=1.8,linestyle='--',zorder=5)
sp=sang.geometry.iloc[0].representative_point(); m.text(sp.x,sp.y,'Sangalkam',fontsize=9.5,style='italic',weight='bold',color='#5A2A10',ha='center',zorder=6)
bam.plot(ax=m,color=BAM,edgecolor='#7A2E0B',linewidth=2.2,hatch='///',alpha=0.95)
xmin,ymin,xmax,ymax=dep.total_bounds; px=(xmax-xmin)*0.05; py=(ymax-ymin)*0.08
m.set_xlim(xmin-px,xmax+px); m.set_ylim(ymin-py,ymax+py); m.set_aspect('equal')
off={'Dakar':(0,0),'Guédiawaye':(-1500,1800),'Pikine':(0,-300),'Keur Massar':(0,0),'Rufisque':(4000,-6000)}
for _,r in dep.iterrows():
    p=r.geometry.representative_point(); dx,dy=off[r.departement]
    m.annotate(r.departement,(p.x,p.y),(p.x+dx,p.y+dy),ha='center',fontsize=11,weight='bold',color=DARK,
      arrowprops=dict(arrowstyle='-',color='#555',lw=0.7) if (dx or dy) and r.departement!='Rufisque' else None,
      bbox=dict(boxstyle='round,pad=0.25',fc='white',ec='none',alpha=0.75))
bp=bam.geometry.iloc[0].representative_point()
m.text(bp.x,bp.y,'BAMBILOR',ha='center',va='center',fontsize=12,weight='bold',color='white',
       bbox=dict(boxstyle='round,pad=0.3',fc='#7A2E0B',ec='none'))
# grille UTM
xt=np.arange(np.ceil((xmin-px)/10000)*10000,xmax+px,10000); yt=np.arange(np.ceil((ymin-py)/10000)*10000,ymax+py,10000)
m.set_xticks(xt); m.set_yticks(yt); m.grid(color='#9AA3B5',lw=0.4,ls='--')
m.set_xticklabels([f'{int(v):,}'.replace(',',' ') for v in xt],fontsize=8); m.set_yticklabels([f'{int(v):,}'.replace(',',' ') for v in yt],fontsize=8,rotation=90,va='center')
m.tick_params(top=True,right=True,labeltop=True,labelright=True,length=3)
for s in m.spines.values(): s.set_linewidth(1.5); s.set_color(DARK)
# nord
m.annotate('',xy=(0.95,0.95),xytext=(0.95,0.85),xycoords='axes fraction',arrowprops=dict(facecolor=DARK,width=6,headwidth=18,headlength=16))
m.text(0.95,0.96,'N',transform=m.transAxes,ha='center',va='bottom',fontsize=16,weight='bold',color=DARK)
# échelle 0-5-10 km
x0=xmin+px*0.3; y0=ymin-py*0.55; h=500
for i,c in enumerate(['black','white','black','white']):
    m.add_patch(Rectangle((x0+i*2500,y0),2500,h,fc=c,ec='black',lw=0.8))
for v in (0,5,10): m.text(x0+v*1000,y0+h*1.6,str(v),ha='center',fontsize=9)
m.text(x0+10000+700,y0+h*1.6,'km',fontsize=9)
m.text(0.015,0.94,'Dakar · Guédiawaye · Pikine · Keur Massar · Rufisque',transform=m.transAxes,fontsize=12,color='#3B4256',weight='bold')
# encart Sénégal
a=fig.add_axes([0.03,0.53,0.24,0.29]); a.set_facecolor(SEA)
pays[pays.country!='SN'].plot(ax=a,color='#ECECEC',edgecolor='#BBB',lw=0.4)
regsn.plot(ax=a,color='#DCD6EE',edgecolor='#8C86A8',lw=0.4)
pays[pays.country=='SN'].boundary.plot(ax=a,color=DARK,lw=0.9)
dep.dissolve().plot(ax=a,color='#C0392B',edgecolor='#C0392B',lw=1)
sb=pays[pays.country=='SN'].total_bounds; a.set_xlim(sb[0]-30000,sb[2]+30000); a.set_ylim(sb[1]-30000,sb[3]+30000)
c=dep.dissolve().geometry.iloc[0].centroid
a.annotate('Région de\nDakar',(c.x,c.y),(c.x+90000,c.y+110000),fontsize=8,weight='bold',color='#C0392B',arrowprops=dict(arrowstyle='->',color='#C0392B'))
a.text(0.55,0.45,'SÉNÉGAL',transform=a.transAxes,fontsize=10,weight='bold',color='#4A4560',ha='center')
a.text(0.5,0.08,'GAMBIE',transform=a.transAxes,fontsize=6.5,color='#777',ha='center')
a.set_xticks([]); a.set_yticks([]); a.set_aspect('equal')
fig.text(0.03,0.83,'SITUATION AU SÉNÉGAL',fontsize=11,weight='bold',color=DARK)
# encart Bambilor
b=fig.add_axes([0.03,0.20,0.24,0.29]); b.set_facecolor(SEA)
bb=bam.total_bounds; pad=2500
dep.plot(ax=b,color=[COL[d] for d in dep.departement],edgecolor='white',lw=1)
bam.plot(ax=b,color=BAM,edgecolor='#7A2E0B',lw=2)
b.set_xlim(bb[0]-pad,bb[2]+pad); b.set_ylim(bb[1]-pad,bb[3]+pad); b.set_aspect('equal'); b.set_xticks([]); b.set_yticks([])
b.text(bp.x,bp.y,'Bambilor',ha='center',fontsize=10,weight='bold',color='white')
b.text(0.97,0.04,f'≈ {bam.area.iloc[0]/1e6:.0f} km²',transform=b.transAxes,ha='right',fontsize=8.5,color=DARK,bbox=dict(fc='white',ec='none',alpha=0.8))
fig.text(0.03,0.50,'COMMUNE DE BAMBILOR',fontsize=11,weight='bold',color=DARK)
fig.text(0.03,0.175,'Département de Rufisque · Région de Dakar',fontsize=9,color='#444')
# légende
h=[mp.Patch(fc=COL[k],ec='#777',label=k) for k in COL]+[mp.Patch(fc=BAM,ec='#7A2E0B',hatch='///',lw=1.5,label='Commune de Bambilor'),mp.Patch(fc='none',ec='#7A2E0B',ls='--',label='Commune de Sangalkam (a reçu 5 villages de Bambilor)'),mp.Patch(fc='#ddd',ec='white',label='Limites communales')]
fig.legend(handles=h,loc='lower left',bbox_to_anchor=(0.30,0.025),ncol=4,fontsize=11,frameon=False,title='Légende',title_fontproperties={'weight':'bold'},alignment='left')
fig.text(0.03,0.10,'Réalisée par :\nAstou Gaye & Coumba Laobé Fall',fontsize=10,color=DARK,weight='bold')
fig.text(0.03,0.025,'Sources : OpenStreetMap via Overture Maps (déc. 2026) ;\nANSD, RGPH-5 Dakar (avr. 2026) : 5 départements\nSCR : WGS 84 / UTM zone 28N (EPSG:32628)',fontsize=8.5,color='#555')
for _a in (m,a,b): _a.set_xlabel(''); _a.set_ylabel('')
out='/home/user/Ndiaye/carte_bambilor/carte_departements_dakar_bambilor_2026'
fig.savefig(out+'.png',dpi=300); fig.savefig(out+'.pdf'); print('ok')
