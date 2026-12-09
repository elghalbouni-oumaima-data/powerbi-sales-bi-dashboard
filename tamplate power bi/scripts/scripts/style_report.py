import json, uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAGES = ROOT / 'Rose_Sales_Analytics.Report' / 'definition' / 'pages'
BLACK = '#080808'
SIDEBAR = '#BC6C82'
BORDEAUX = '#59000F'
RED = '#AD0030'
WHITE = '#FFFFFF'

def lit(value):
    return {'expr': {'Literal': {'Value': value}}}

def color(value):
    return {'solid': {'color': lit("'" + value + "'")}}

for page_dir in [p for p in PAGES.iterdir() if p.is_dir()]:
    if not (page_dir / 'page.json').exists():
        continue
    page = json.loads((page_dir / 'page.json').read_text(encoding='utf-8'))
    page['objects'] = {
      'background': [{'properties': {'color': color(BLACK), 'transparency': lit('0D')}}],
      'outspace': [{'properties': {'color': color(BLACK), 'transparency': lit('0D')}}]
    }
    (page_dir / 'page.json').write_text(json.dumps(page, indent=2), encoding='utf-8')
    visuals_dir = page_dir / 'visuals'
    # Give all existing report elements a dark canvas, subtle burgundy border and rounded card feel.
    for path in visuals_dir.glob('*/visual.json'):
        v = json.loads(path.read_text(encoding='utf-8'))
        vis = v.get('visual', {})
        objects = vis.setdefault('visualContainerObjects', {})
        if vis.get('visualType') not in ('basicShape', 'pageNavigator'):
            objects['background'] = [{'properties': {'show': lit('true'), 'color': color(BORDEAUX), 'transparency': lit('0D')}}]
            objects['border'] = [{'properties': {'show': lit('true'), 'color': color(RED), 'radius': lit('6D'), 'width': lit('1D')}}]
            objects['dropShadow'] = [{'properties': {'show': lit('true'), 'preset': lit("'BottomRight'")}}]
        pos = v.get('position', {})
        if pos.get('x', 999) < 240 and vis.get('visualType') == 'slicer':
            pos['x'] = 16; pos['width'] = 208; pos['height'] = 82
            old_y = pos.get('y', 0)
            pos['y'] = 290 + max(0, (old_y - 110) // 135) * 92
        path.write_text(json.dumps(v, indent=2), encoding='utf-8')
    # Native shape panel behind the navigation and filters.
    panel = {
      '$schema': 'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.7.0/schema.json',
      'name': uuid.uuid4().hex[:20], 'position': {'x': 0, 'y': 0, 'z': -1, 'height': 720, 'width': 240, 'tabOrder': 0},
      'visual': {'visualType': 'basicShape', 'objects': {
        'fill': [{'properties': {'show': lit('true'), 'fillColor': color(SIDEBAR), 'transparency': lit('0D')}}],
      }, 'drillFilterOtherVisuals': False}
    }
    panel_dir = visuals_dir / 'rose_sidebar_panel'; panel_dir.mkdir(exist_ok=True)
    (panel_dir / 'visual.json').write_text(json.dumps(panel, indent=2), encoding='utf-8')
    # Native page navigator. Power BI generates one active-page-aware button per report page.
    nav = {
      '$schema': 'https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.7.0/schema.json',
      'name': uuid.uuid4().hex[:20], 'position': {'x': 14, 'y': 84, 'z': 2, 'height': 190, 'width': 212, 'tabOrder': 1},
      'visual': {'visualType': 'pageNavigator', 'objects': {
        'layout': [{'properties': {'orientation': lit('1'), 'rowCount': lit('5'), 'columnCount': lit('1'), 'cellPadding': lit('4')}}],
        'shape': [{'properties': {'tileShape': lit("'rectangleRounded'"), 'rectangleRoundedCurve': lit('8D')}}],
        'fill': [{'selector': {'id': 'default'}, 'properties': {'show': lit('true'), 'fillColor': color(RED), 'transparency': lit('0D')} }],
        'text': [{'selector': {'id': 'default'}, 'properties': {'show': lit('true'), 'fontSize': lit('11D'), 'fontColor': color(WHITE), 'bold': lit('true')}},
                 {'selector': {'id': 'selected'}, 'properties': {'show': lit('true'), 'fontSize': lit('11D'), 'fontColor': color(WHITE), 'bold': lit('true')}}]
      }, 'drillFilterOtherVisuals': False}
    }
    nav_dir = visuals_dir / 'rose_page_navigation'; nav_dir.mkdir(exist_ok=True)
    (nav_dir / 'visual.json').write_text(json.dumps(nav, indent=2), encoding='utf-8')
