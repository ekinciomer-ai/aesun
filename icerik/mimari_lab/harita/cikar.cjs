const t=require('topojson-client'),fs=require('fs');const out={};
for(const r of['10m','50m']){const w=JSON.parse(fs.readFileSync(`node_modules/world-atlas/countries-${r}.json`));const lon=[-10,142],lat=[-34,78];
const kes=a=>a.filter(l=>l.some(p=>p[0]>lon[0]&&p[0]<lon[1]&&p[1]>lat[0]&&p[1]<lat[1])).map(l=>l.map(p=>[+p[0].toFixed(3),+p[1].toFixed(3)]));
const land=t.merge(w,w.objects.countries.geometries);let P=[];land.coordinates.forEach(p=>p.forEach(q=>P.push(q)));
out[r]={kara:kes(P),sinir:kes(t.mesh(w,w.objects.countries,(a,b)=>a!==b).coordinates)};
if(r=='10m')out.ulke=Object.fromEntries(t.feature(w,w.objects.countries).features.filter(f=>['Mongolia','Kyrgyzstan','Afghanistan','Iran','Turkmenistan','Turkey'].includes(f.properties.name)).map(f=>[f.properties.name,kes(f.geometry.type=='Polygon'?f.geometry.coordinates:f.geometry.coordinates.flat())]));}
fs.writeFileSync('veri.json',JSON.stringify(out));for(const k of['10m','50m'])console.log(k,out[k].kara.flat().length,out[k].sinir.flat().length);
