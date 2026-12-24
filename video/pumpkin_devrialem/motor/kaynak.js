import {geoNaturalEarth1,geoPath,geoGraticule10,geoInterpolate,geoEquirectangular} from 'd3-geo';import {feature} from 'topojson-client';import i10 from 'world-atlas/land-10m.json';import w from 'world-atlas/countries-110m.json';
window.GEO={ince:feature(i10,i10.objects.land),geoEquirectangular,geoNaturalEarth1,geoPath,geoGraticule10,geoInterpolate,land:feature(w,w.objects.countries)};
