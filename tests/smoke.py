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
 t=b.new_page(viewport={'width':1180,'height':820},is_mobile=True,has_touch=True,device_scale_factor=1);t.on('pageerror',lambda e:errors.append(str(e)));t.set_content(H.read_text(),wait_until='load');t.evaluate('chooseWorkspace("touch")');t.evaluate('command("quick09")');t.locator('.release09[open] input').fill('Page settings');t.locator('.r09-list button').first.tap();assert not errors,errors; print('PASS: command palette, SEO editing, escaped export, diagnostics, tablet modal');b.close()
