# 17.12: #79-81 (render 80-82) için 16.12 standardı — çarpmadan oylamaya kadar tam siyah ekran, yazı imp+.15'te; #79 (render80, ölümlü) karar bölümünde sahne çarpma öncesinde dondurulur
s=open('scene.html').read()
for N in (80,81,82):
  a=s.index(f"window.renderMit{N}=");b=s.index("tags.innerHTML=tg;return true};",a);seg=s[a:b]
  o=f"if(t<T{N}.poll&&d>=0){{blk=Math.max(blk,d<.5?1:1-sm((d-.5)/.4))}}";assert o in seg,(N,'blk');seg=seg.replace(o,f"if(t<T{N}.poll&&d>=0){{blk=1}}")
  seg=seg.replace(f"t>=T{N}._imp+.4",f"t>=T{N}._imp+.15").replace(f"fadeIn(t,T{N}._imp+.4)",f"fadeIn(t,T{N}._imp+.15)")
  if N==80: o="const lt=lt80(t);";assert o in seg;seg=seg.replace(o,"const lt=t>=T80.karar?Math.min(lt80(t),5.2):lt80(t);")
  s=s[:a]+seg+s[b:]
open('scene.html','w').write(s)
