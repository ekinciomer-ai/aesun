#!/bin/bash
# mehmetali: Claude Code 2.1.112'ye geri (sunucu CPU'su SSE4.2 desteklemiyor), otomatik güncelleme kalıcı kapalı; giriş bilgileri korunur.
U=mehmetali; H=/home/$U
sudo -u $U -H bash -lc '
export PATH=$HOME/.local/node/bin:$HOME/.local/bin:$PATH
rm -f $HOME/.local/bin/claude; rm -rf $HOME/.local/share/claude
npm i -g @anthropic-ai/claude-code@2.1.112 >/tmp/cc.log 2>&1 || tail -3 /tmp/cc.log; rm -f /tmp/cc.log
mkdir -p $HOME/.claude
python3 - <<P
import json,os
p=os.path.expanduser("~/.claude/settings.json")
try: d=json.load(open(p))
except Exception: d={}
d["autoUpdates"]=False
d.setdefault("env",{})["DISABLE_AUTOUPDATER"]="1"
json.dump(d,open(p,"w"),indent=2)
P
'
for f in $H/.bashrc $H/.profile; do grep -q DISABLE_AUTOUPDATER $f || { echo 'export DISABLE_AUTOUPDATER=1' >> $f; chown $U:$U $f; }; done
echo "NOT: O1 claude: $(sudo -u $U -H bash -lc 'claude --version' 2>&1 | tail -1 | cut -c1-80) · giriş kaydı: $([ -f $H/.claude/.credentials.json ] && echo korunuyor || echo 'yok, ilk açılışta giriş ister')"
