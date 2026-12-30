#!/usr/bin/env python3
"""Fetch Samsung Keyboard 5.9.50.57 Samsung-signed APK from mirrors."""
import hashlib,re,sys,urllib.request,http.cookiejar
UA={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36','Accept-Language':'en-US'}
def get(u,ref=None):
 h=dict(UA)
 if ref:h['Referer']=ref
 return urllib.request.urlopen(urllib.request.Request(u,headers=h),timeout=120)
urls=[
 'https://www.apkmirror.com/apk/samsung-electronics-co-ltd/samsung-honey-board/samsung-keyboard-5-9-50-57-release/samsung-keyboard-5-9-50-57-android-apk-download/',
 'https://apkcombo.com/samsung-keyboard/com.samsung.android.honeyboard/download/apk',
 'https://apkpure.com/samsung-keyboard/com.samsung.android.honeyboard/download',
]
for u in urls:
 try:
  r=get(u); data=r.read(); print(u,r.status,len(data),r.headers.get_content_type())
  open('page.html','wb').write(data)
  txt=data.decode('utf8','ignore')
  for pat in [r'href="([^"]*download\.php[^"]*)"',r'href="([^"]*\.apk[^"]*)"',r'"downloadUrl"\s*:\s*"([^"]+)"']:
   for m in re.findall(pat,txt)[:5]: print(' link',m[:200])
 except Exception as e: print(u,'ERR',e)
