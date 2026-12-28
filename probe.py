import json, socket, time
from datetime import datetime, timezone
from pathlib import Path
p=Path('status.json')
try:
    data=json.loads(p.read_text(encoding='utf-8'))
    history=data.get('history',[])
    if not isinstance(history,list): history=[]
except (OSError,ValueError): history=[]
links={}
for name,host in [('algar','ieabararaquaravx.ddns.net'),('vivo','ieabararaquaravx02.ddns.net')]:
    start=time.monotonic()
    try:
        with socket.create_connection((host,8443),timeout=8): pass
        links[name]={'up':True,'ms':round((time.monotonic()-start)*1000)}
    except (OSError,TimeoutError): links[name]={'up':False,'ms':None}
history.append({'time':datetime.now(timezone.utc).isoformat(),'links':links})
p.write_text(json.dumps({'history':history[-288:]},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(links)
