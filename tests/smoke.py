from playwright.sync_api import sync_playwright
from pathlib import Path
import os
P=Path(os.environ.get('RUNNER_TEMP','/tmp')); H=Path(__file__).resolve().parents[1]/'web'/'index.html'
with sync_playwright() as pw:
 b=pw.chromium.launch(args=['--no-sandbox']); p=b.new_page(viewport={'width':1440,'height':900}); errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(H.read_text(),wait_until='load');p.locator('#quick09').click();p.locator('.release09[open] input').fill('Page settings');p.locator('.r09-list button').first.click();p.locator('[name=title]').fill('Portfolio & test');p.locator('[name=description]').fill('A description <and> more');p.locator('[name=lang]').fill('fr');p.locator('[data-save09]').click();assert p.evaluate('current().seo.title')=='Portfolio & test';html=p.evaluate('exportPage(current())');assert '<title>Portfolio &amp; test</title>' in html;assert 'content="A description &lt;and&gt; more"' in html;assert '<html lang="fr">' in html;assert p.evaluate('current().seo.lang')=='fr';p.keyboard.press('Control+k');p.locator('.release09[open] input').fill('Website check');p.locator('.r09-list button').first.click();assert p.locator('.release09[open] header strong').inner_text()=='Website check';p.locator('[data-checkclose09]').click();p.locator('#quick09').click();p.locator('.release09[open] [data-close09]').click();assert not errors,errors

 # Free-placement regression: nested flow content becomes an absolute page layer.
 p.evaluate("""commit(()=>{let root=make('Grid'),n=make('Text');root.style={display:'grid','grid-template-columns':'1fr',width:'100%',height:'320px',padding:'24px'};n.text='Move this text';n.style={width:'160px',margin:'0','align-self':'start'};root.children=[n];current().nodes=[root];selection=n.id;device='desktop';zoomMode='75%'},'Free placement fixture')""")
 p.wait_for_timeout(150)
 node=p.evaluate('selection');parent=p.evaluate('locate(selection).parent.id');original=p.evaluate('selectedNode().style');el=p.locator('#site [data-node="'+node+'"]')
 p.locator('#freeTool').click()
 before=p.evaluate("""(()=>{let r=document.querySelector('#site [data-node="'+selection+'"]').getBoundingClientRect(),s=document.querySelector('#site').getBoundingClientRect(),z=s.width/document.querySelector('#site').offsetWidth;return [(r.left-s.left)/z,(r.top-s.top)/z,z]})()""")
 r=el.bounding_box();x=r['x']+20;y=r['y']+10
 p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+91,y+67,steps=12);p.mouse.up()
 p.wait_for_timeout(100)
 assert p.evaluate('locate(selection).parent===null && !!selectedNode().freePlacement'), 'Nested layer was not placed on page'
 st=p.evaluate('selectedNode().style')
 assert st['position']=='absolute'
 assert abs(float(st['left'][:-2])-(before[0]+91/before[2]))<=2,st
 assert abs(float(st['top'][:-2])-(before[1]+67/before[2]))<=2,st
 assert 'position:absolute' in p.evaluate('exportPage(current())')
 assert p.evaluate('exportPage(current()).includes(".site{position:relative;min-height:")')
 p.locator('#undo').click();assert p.evaluate('locate(selection).parent.id')==parent
 p.locator('#redo').click();assert p.evaluate('!!selectedNode().freePlacement')
 p.locator('[data-device=mobile]').click();p.wait_for_timeout(100)
 mobile_before=p.evaluate('styleFor(selectedNode()).left')
 r=el.bounding_box();p.mouse.move(r['x']+20,r['y']+10);p.mouse.down();p.mouse.move(r['x']+43,r['y']+29,steps=8);p.mouse.up()
 p.wait_for_timeout(100)
 assert p.evaluate('styleFor(selectedNode()).left')!=mobile_before
 assert p.evaluate('selectedNode().style.left')==st['left']
 # Verify keyboard movement, input isolation, alignment and copies.
 left=p.evaluate('parseFloat(styleFor(selectedNode()).left)')
 p.keyboard.press('ArrowRight');p.keyboard.press('Shift+ArrowRight')
 assert p.evaluate('parseFloat(styleFor(selectedNode()).left)')==left+11
 p.locator('[data-free-align="0"]').click()
 assert p.evaluate('styleFor(selectedNode()).left')=='0px'
 p.locator('[data-free-align="0.5"]').click()
 assert p.evaluate('parseFloat(styleFor(selectedNode()).left)')>0
 p.keyboard.press('Control+d')
 assert p.evaluate('selection')!=node and p.evaluate('locate(selection).parent===null')
 p.keyboard.press('Control+z')
 assert p.evaluate('selection')==node
 p.keyboard.press('Control+y')
 assert p.evaluate('selection')!=node
 p.keyboard.press('Control+z')
 p.evaluate('command("page-duplicate")')
 assert p.evaluate('current().nodes.some(n=>n.freePlacement && n.freePlacement.page===current().id && !!locate(n.freePlacement.parent))')
 p.locator('#undo').click()
 p.locator('[data-placement=flow]').click()
 assert p.evaluate('locate(selection).parent.id')==parent
 assert p.evaluate('selectedNode().style')==original
 assert not errors,errors
 assert p.locator('#freeTool').get_attribute('aria-pressed')=='false'

 # A newly inserted paragraph stretches across an otherwise empty page.
 p.evaluate("""commit(()=>{let n=make('Text');n.text='Short';current().nodes=[n];selection=n.id;device='desktop';zoomMode='Fit'},'Auto width text')""")
 p.locator('#freeTool').click()
 para=p.locator('#site p').first
 r=para.bounding_box()
 p.mouse.move(r['x']+9,r['y']+6);p.mouse.down();p.mouse.move(r['x']+141,r['y']+156,steps=10);p.mouse.up()
 assert p.evaluate("parseFloat(selectedNode().style.left)>100 && parseFloat(selectedNode().style.width)<160 && parseFloat(selectedNode().style.top)>120")
 p.keyboard.press('Control+c')
 p.evaluate("(()=>{const grid=make('Grid');current().nodes.unshift(grid);selectNode(grid.id);render()})()")
 p.keyboard.press('Control+v')
 assert p.evaluate('!!selectedNode().freePlacement && !locate(selection).parent')
 p.evaluate("commit(()=>{selectedNode().text='Long text '.repeat(100);selectedNode().style.width='80px'},'Wrap')")
 out=b.new_page(viewport={'width':1000,'height':700});out.on('pageerror',lambda e:errors.append(str(e)))
 out.set_content(p.evaluate('exportPage(current())'))
 out.wait_for_function("""()=>{const root=document.querySelector('main.site'),layer=root.lastElementChild;return root.offsetHeight>=layer.offsetTop+layer.scrollHeight}""",timeout=4000)
 out.close()
 assert not errors,errors
 print('PASS: auto-sized text, short page drag, paste into page root, exported content growth')
 print('PASS: free drag at scaled zoom, absolute export, undo/redo, responsive coordinates, restore flow')
 # Typography, imported font reuse, persistence and standalone export
 p.evaluate("(()=>{let n=make('Text');current().nodes=[n];selection=n.id;device='desktop';render()})()")
 p.locator('#fontPicker').click()
 p.get_by_role('searchbox',name='Search fonts').fill('monospace')
 p.locator('.font-choice').first.click()
 assert p.evaluate("selectedNode().style['font-family']")=='monospace'
 font=next(Path('/usr/share/fonts').rglob('DejaVuSans.ttf'),None) or next(Path('/usr/share/fonts').rglob('*.ttf'))
 def import_face():
  with p.expect_file_chooser() as picker:
   p.locator('#fontImport').click()
  picker.value.set_files(font)
  p.wait_for_function("()=>doc.fonts?.length===1 && selectedNode().style['font-family'].startsWith('cwfont-')",timeout=6000)
 import_face()
 p.evaluate('restoreState(snapshot())')
 assert p.evaluate("validDoc(doc) && doc.fonts.length===1")
 assert p.evaluate("""async()=> (await document.fonts.load('16px '+doc.fonts[0].id)).length===1""")
 p.locator('#fontPicker').click()
 p.locator('.font-box input[type=search]').fill('monospace')
 p.locator('.font-choice').first.click()
 import_face()
 assert p.evaluate('doc.fonts.length')==1
 exported=p.evaluate('exportPage(current())')
 assert 'data:font/ttf;base64,' in exported
 face=p.evaluate('doc.fonts[0].id')
 viewer=b.new_page();viewer.set_content(exported)
 assert viewer.evaluate("async id=>(await document.fonts.load('16px '+id)).length===1",face)
 viewer.close()
 p.locator('#undo').click()
 assert p.evaluate("selectedNode().style['font-family']")=='monospace'
 assert 'data:font/ttf;base64,' not in p.evaluate('exportPage(current())')
 assert not errors,errors
 print('PASS: font selection, TTF loading, project reload, duplicate import, undo and standalone font export')
 # Numeric size entry and smart guides
 p.evaluate("""(()=>{let a=make('Text'),b=make('Text');a.text='First';b.text='Second';a.style={position:'absolute',top:'50px',left:'50px',width:'80px',height:'30px',margin:'0'};b.style={position:'absolute',top:'240px',left:'300px',width:'100px',height:'40px',margin:'0'};current().nodes=[a,b];selection=a.id;device='desktop';zoomMode='75%';render()})()""")
 def size_field(k,v,expected):
  field=p.locator('input[data-css="'+k+'"]')
  field.fill(v);field.press('Enter')
  assert p.evaluate("k=>selectedNode().style[k]",k)==expected,(k,p.evaluate("selectedNode().style"))
 size_field('font-size','16.5','16.5px')
 size_field('line-height','24','24px')
 size_field('line-height','1.25','1.25')
 size_field('letter-spacing','-0.5','-0.5px')
 size_field('padding','2 4 1rem 0','2px 4px 1rem 0px')
 size_field('padding','0','0px')
 size_field('width','60%','60%')
 size_field('width','80','80px')
 assert p.locator('input[data-css=width]').input_value()=='80'
 p.evaluate("document.querySelector('#stage').scrollTop=0")
 if p.locator('#freeTool').get_attribute('aria-pressed')!='true':p.locator('#freeTool').click()
 def near_drag():
  r=p.locator('#site p').first.bounding_box();x=r['x']+10;y=r['y']+10
  p.mouse.move(x,y);p.mouse.down();p.mouse.move(x+247*.75,y+187*.75,steps=10)
 near_drag()
 assert p.locator('[data-snap-guide]:visible').count()==2
 p.keyboard.down('Alt')
 assert p.locator('[data-snap-guide]:visible').count()==0
 p.keyboard.up('Alt');p.mouse.up()
 assert p.evaluate("[selectedNode().style.left,selectedNode().style.top]")==['300px','240px'],p.evaluate('selectedNode().style')
 assert p.locator('[data-snap-guide]').count()==0
 assert 'data-snap-guide' not in p.evaluate('exportPage(current())')
 p.locator('#undo').click();p.locator('#snapObjects').uncheck();near_drag();p.mouse.up()
 assert p.evaluate("selectedNode().style.left")!='300px'
 assert not errors,errors
 print('PASS: numeric dimensions, shorthand, explicit units, snapping at 75%, guides, Alt bypass, disabled snapping')
 t=b.new_page(viewport={'width':1180,'height':820},is_mobile=True,has_touch=True,device_scale_factor=1);t.on('pageerror',lambda e:errors.append(str(e)));t.set_content(H.read_text(),wait_until='load');t.evaluate('chooseWorkspace("touch")');t.evaluate('command("quick09")');t.locator('.release09[open] input').fill('Page settings');t.locator('.r09-list button').first.tap();assert not errors,errors; print('PASS: command palette, SEO editing, escaped export, diagnostics, tablet modal');b.close()
