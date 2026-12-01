import json,re
r=lambda p:open(p,encoding='utf-8').read()
repo=json.load(open('repo.json',encoding='utf-8'))
js=r('src/engine.js')+'\n'+r('src/demos0.js')+'\n'+r('src/data0.js')+'\n'
html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>sysDesign101</title>
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A//www.w3.org/2000/svg%22%20viewBox%3D%220%200%2064%2064%22%3E%3Crect%20x%3D%221.5%22%20y%3D%221.5%22%20width%3D%2261%22%20height%3D%2261%22%20rx%3D%2216%22%20fill%3D%22%230E1B2E%22%20stroke%3D%22%23FFFFFF%22%20stroke-opacity%3D%22.14%22/%3E%3Cpath%20d%3D%22M47%2015H25a9%209%200%200%200-9%209a8%208%200%200%200%208%208h16a8%208%200%200%201%208%208a9%209%200%200%201-9%209H17%22%20fill%3D%22none%22%20stroke%3D%22%23FFD43B%22%20stroke-width%3D%227.5%22%20stroke-linecap%3D%22round%22%20stroke-linejoin%3D%22round%22/%3E%3Cpath%20d%3D%22M8%2032H56%22%20stroke%3D%22%234C7DFF%22%20stroke-width%3D%223%22%20stroke-linecap%3D%22round%22/%3E%3Ccircle%20cx%3D%2247%22%20cy%3D%2215%22%20r%3D%225.5%22%20fill%3D%22%23fff%22%20stroke%3D%22%230E1B2E%22%20stroke-width%3D%223%22/%3E%3Crect%20x%3D%2224%22%20y%3D%2225.5%22%20width%3D%2216%22%20height%3D%2213%22%20rx%3D%226.5%22%20fill%3D%22%23fff%22%20stroke%3D%22%230E1B2E%22%20stroke-width%3D%223%22/%3E%3Ccircle%20cx%3D%2217%22%20cy%3D%2249%22%20r%3D%225.5%22%20fill%3D%22%23fff%22%20stroke%3D%22%230E1B2E%22%20stroke-width%3D%223%22/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100,800..900&family=Atkinson+Hyperlegible+Next:wght@400;500;700&family=JetBrains+Mono:wght@400;500&display=swap">
<style>{r('src/theme.css')}
{r('src/styles.css')}</style></head>
<body><main id="app"></main>
<script>
const REPO={json.dumps(repo,ensure_ascii=False)};
{r('src/engine.js')}
{r('src/demos0.js')}
{r('src/demos1.js')}
{r('src/demos2.js')}
{r('src/demos3.js')}
{r('src/demos4.js')}
{r('src/demos5.js')}
{r('src/demos6.js')}
{r('src/demos7.js')}
{r('src/demos8.js')}
{r('src/demos9.js')}
{r('src/data0.js')}
{r('src/data0b.js')}
{r('src/data1.js')}
{r('src/data1b.js')}
{r('src/data2.js')}
{r('src/data2b.js')}
{r('src/data3.js')}
{r('src/data3b.js')}
{r('src/data4.js')}
{r('src/data4b.js')}
{r('src/data5.js')}
{r('src/data5b.js')}
{r('src/data6.js')}
{r('src/data6b.js')}
{r('src/data7.js')}
{r('src/data7b.js')}
{r('src/data8.js')}
{r('src/data8b.js')}
{r('src/data9.js')}
{r('src/data9b.js')}
{r('src/data10.js')}
{r('src/data10b.js')}
{r('src/data11.js')}
{r('src/data11b.js')}
{r('src/data12.js')}
{r('src/data13.js')}
{r('src/data13b.js')}
{r('src/data14.js')}
{r('src/data14b.js')}
{r('src/phasextra.js')}
window.addEventListener('hashchange',route);route();
</script></body></html>'''
open('index.html','w',encoding='utf-8').write(html)
print(len(html))
