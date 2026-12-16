# 16.12: #76-78 sonrası yamalar — çarpmadan oylamaya kadar siyah ekran tam (yazı imp+.15'te), #77 (render78, ölümlü) karar bölümünde sahne çarpma öncesinde dondurulur
s=open('scene.html').read()
for N in (77,78,79):
  a=s.index(f"window.renderMit{N}=");b=s.index("tags.innerHTML=tg;return true};",a);seg=s[a:b]
  seg=seg.replace(f"if(t<T{N}.poll&&d>=0){{blk=Math.max(blk,d<.5?1:1-sm((d-.5)/.4))}}",f"if(t<T{N}.poll&&d>=0){{blk=1}}")
  seg=seg.replace(f"t>=T{N}._imp+.4",f"t>=T{N}._imp+.15").replace(f"fadeIn(t,T{N}._imp+.4)",f"fadeIn(t,T{N}._imp+.15)")
  if N==78: seg=seg.replace("const lt=lt78(t);","const lt=t>=T78.karar?Math.min(lt78(t),5.2):lt78(t);")
  s=s[:a]+seg+s[b:]
open('scene.html','w').write(s)
