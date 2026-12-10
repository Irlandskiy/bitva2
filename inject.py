# Вставляет в play.html всё, чтобы игру можно было поставить на главный экран iPhone/Android. Запускать после каждого обновления play.html.
s=open('play.html',encoding='utf-8').read()
if 'manifest.webmanifest' not in s:
    head='<link rel="manifest" href="manifest.webmanifest"><link rel="apple-touch-icon" href="apple-touch-icon.png"><link rel="icon" href="favicon.png"><meta name="apple-mobile-web-app-title" content="Битва 2"><meta name="theme-color" content="#0b1020">'
    s=s.replace('<meta charset="utf-8">','<meta charset="utf-8">'+head,1)
    sw='<script>if("serviceWorker" in navigator)addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}))</script>'
    i=s.rfind('</body>');s=s[:i]+sw+s[i:] if i>0 else s+sw
    open('play.html','w',encoding='utf-8').write(s)
print('ok', 'manifest.webmanifest' in s)
