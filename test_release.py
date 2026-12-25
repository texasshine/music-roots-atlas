from playwright.sync_api import sync_playwright
from pathlib import Path
import json,os
p=Path('index.html').resolve().as_uri()
with sync_playwright() as a:
 b=a.chromium.launch(**({'executable_path':os.environ['CHROMIUM_PATH']} if os.environ.get('CHROMIUM_PATH') else {}),args=['--no-sandbox'])
 for w,h in [(390,844),(844,390),(1366,800)]:
  page=b.new_page(viewport=dict(width=w,height=h),reduced_motion='reduce')
  page.set_default_timeout(8000)
  errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
  page.goto(p);page.wait_for_selector('#instruments')
  assert page.inner_text('#total')=='5351 MAPPED',page.inner_text('#total')
  page.click('#routes');assert page.get_by_text('Discover Music Roots',exact=True).is_visible()
  page.get_by_role('button',name='From New Orleans to Chicago').click()
  assert page.inner_text('#total')=='1 MAPPED'
  assert page.get_by_text('Jazz in New Orleans',exact=True).is_visible()
  page.click('#guideNext');assert page.inner_text('#total')=='2 MAPPED'
  assert page.get_by_text('A second cornet in Chicago',exact=True).is_visible()
  page.screenshot(path=f'journey-{w}.png')
  page.click('#edgeOpen');assert page.get_by_text('Documented movement',exact=True).count()>=1
  page.click('#exit');page.click('#guideNext')
  assert page.inner_text('#total')=='3 MAPPED'
  page.click('#guideExit');assert page.inner_text('#total')=='5351 MAPPED'
  page.click('#listen');assert '28 entries' in page.inner_text('#radioCount')
  page.select_option('#radioClass','B');assert '2 entries' in page.inner_text('#radioCount')
  page.locator('#radioList summary').first.click()
  assert page.get_by_text('Open the institution’s source page',exact=False).is_visible()
  assert page.locator('#radioList audio').count()==0
  page.screenshot(path=f'radio-{w}.png')
  page.select_option('#radioClass','C');assert '3 entries' in page.inner_text('#radioCount')
  page.select_option('#radioClass','D');assert '8 entries' in page.inner_text('#radioCount')
  page.select_option('#radioClass','A');assert '15 entries' in page.inner_text('#radioCount')
  page.locator('#radioList summary').first.click();assert page.locator('#radioList audio').count()==1
  # Verify presence of existing local media controls without playing an external recording.
  page.click('#exit');page.click('#routes');page.click('#sameOpen')
  page.fill('#sameYear','1750');page.select_option('#sameSpan','25')
  assert 'records around 1750' in page.inner_text('#sameStatus')
  page.screenshot(path=f'simultaneous-{w}.png');page.click('#sameMap')
  assert 'Time window' in page.inner_text('#modeBadge')
  page.click('#exitMode');assert page.inner_text('#total')=='5351 MAPPED'
  page.click('#routes');page.click('#makersOpen')
  assert page.locator('#makerList article').count()==11
  page.click('#makersMap');assert page.inner_text('#total')=='11 MAPPED'
  page.click('#exitMode');page.click('#instruments');page.fill('#iname','harpsichord')
  assert 'records' in page.inner_text('#mapList')
  page.click('#iline .row >> nth=0')
  assert page.locator('h1').is_visible()
  page.click('#dismiss');page.click('#clear');page.click('#files')
  page.fill('#term','harpsichord');assert page.locator('#entries summary').count()>0
  assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
  assert not errors,errors
  print(f'PASS {w}×{h}: journeys, evidence, radio A/B/C/D, time window, makers, catalogue, no page errors')
  page.close()
 b.close()
