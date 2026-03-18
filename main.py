import webview
import os
import sys
import base64

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

def get_cat_base64():
    cat_path = resource_path('www/assets/cat.png')
    if not os.path.exists(cat_path):
        return "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAACklEQVR4nGMAAQAABQABDQottAAAAABJRU5ErkJggg=="
    try:
        with open(cat_path, "rb") as f:
            encoded = base64.b64encode(f.read()).decode('utf-8')
            return f"data:image/png;base64,{encoded}"
    except Exception as e:
        return ""

def create_cat_window():
    html_file = resource_path('www/index.html')
    with open(html_file, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    cat_uri = get_cat_base64()
    final_html = html_content.replace("{CAT_IMAGE_BASE64}", cat_uri)
    
    class CatAPI:
        def __init__(self): self.window = None
        def quit_app(self): [w.destroy() for w in webview.windows]
        
        # 【核心升级】：接收 dx(左右) 和 dy(上下)，并且进行全屏幕二维边界碰撞检测！
        def move_window(self, dx, dy, sw, sh):
            if self.window:
                current_x, current_y = self.window.x, self.window.y
                sw = sw or 1920
                sh = sh or 1080
                ww, wh = 180, 180 # 扩大窗口尺寸，防止猫咪大动作出框
                
                nx = max(0, min(current_x + dx, sw - ww))
                ny = max(0, min(current_y + dy, sh - wh))
                
                self.window.move(nx, ny)
                # 返回撞墙状态：[是否撞左右墙, 是否撞上下墙]
                return [nx == 0 or nx == sw - ww, ny == 0 or ny == sh - wh]
    
    api = CatAPI()
    window = webview.create_window(
        'Pixel Cat', html=final_html, 
        width=180, height=180, # 扩大窗口尺寸
        resizable=False, frameless=True, transparent=True, on_top=True, js_api=api
    )
    api.window = window
    webview.start()

if __name__ == '__main__':
    create_cat_window()