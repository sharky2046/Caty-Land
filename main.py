import os
import sys
import webview
import base64
import json

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def get_b64_image(filename):
    path = resource_path(os.path.join('www', 'assets', filename))
    if os.path.exists(path):
        with open(path, "rb") as f:
            return "data:image/png;base64," + base64.b64encode(f.read()).decode('utf-8')
    return ""

def read_html():
    html_path = resource_path(os.path.join('www', 'index.html'))
    with open(html_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    skins = ['ORANGE', 'BLACK', 'GINGER', 'GREY', 'PURPLE', 'WHITE']
    for skin in skins:
        placeholder = f'{{CAT_{skin}}}'
        filename = f'cat_{skin.lower()}.png'
        content = content.replace(placeholder, get_b64_image(filename))
    
    assets_dir = resource_path(os.path.join('www', 'assets'))
    pixel_icons = {}
    if os.path.exists(assets_dir):
        for file in os.listdir(assets_dir):
            if file.startswith('icon_') and file.endswith('.png'):
                icon_name = file.replace('icon_', '').replace('.png', '')
                pixel_icons[icon_name] = get_b64_image(file)
    
    icons_json = json.dumps(pixel_icons)
    content = content.replace('var PIXEL_ICONS = {};', f'var PIXEL_ICONS = {icons_json};')
    return content

class Api:
    def __init__(self): self._window = None
    def set_window(self, window): self._window = window
    def quit_app(self): os._exit(0) 
    def move_window(self, x, y, sw, sh):
        if not self._window: return [False, False]
        nx, ny = self._window.x + x, self._window.y + y
        # 窗口大幅瘦身到 160x180
        hx, hy = (nx < 0 or nx > sw - 160), (ny < 0 or ny > sh - 180)
        self._window.move(int(nx), int(ny))
        return [hx, hy]

if __name__ == '__main__':
    api = Api()
    window = webview.create_window(
        'Caty-Land', 
        html=read_html(), 
        js_api=api,
        width=160, 
        height=180, # 【极简瘦身】：高度降至 180，不再占用桌面
        frameless=True, 
        on_top=True, 
        transparent=True, 
        background_color='#000000'
    )
    api.set_window(window)
    webview.start(debug=False) # 纯净交付