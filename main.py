from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.slider import Slider
from kivy.uix.popup import Popup
from kivy.graphics import Color, Ellipse
from kivy.clock import Clock
from kivy.core.window import Window
import random
import math

class Snowflake:
    def __init__(self, x, y, window_width, window_height):
        self.x = x
        self.y = y
        self.window_width = window_width
        self.window_height = window_height
        self.size = random.uniform(2, 8)
        self.speed = random.uniform(1, 4)
        self.wind = random.uniform(-0.5, 0.5)
        self.alpha = random.uniform(0.3, 1.0)
        self.rotation = random.uniform(0, 360)
        self.rotation_speed = random.uniform(-2, 2)
        
    def update(self, dt):
        self.y -= self.speed
        self.x += self.wind
        self.rotation += self.rotation_speed
        
        # 當雪花落到底部時，重新從頂部開始
        if self.y < -self.size:
            self.y = self.window_height + self.size
            self.x = random.uniform(0, self.window_width)
            
        # 處理左右邊界
        if self.x < -self.size:
            self.x = self.window_width + self.size
        elif self.x > self.window_width + self.size:
            self.x = -self.size

class SnowWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.snowflakes = []
        self.snowflake_count = 100
        self.is_snowing = False
        self.animation_event = None
        
    def start_snow(self):
        if not self.is_snowing:
            self.create_snowflakes()
            self.is_snowing = True
            self.animation_event = Clock.schedule_interval(self.update_snow, 1/60)
            
    def stop_snow(self):
        if self.is_snowing:
            self.is_snowing = False
            if self.animation_event:
                self.animation_event.cancel()
            self.canvas.clear()
            self.snowflakes.clear()
            
    def create_snowflakes(self):
        self.snowflakes.clear()
        # 創建均勻分佈的雪花
        for i in range(self.snowflake_count):
            x = random.uniform(0, self.width)
            y = random.uniform(0, self.height * 2)  # 讓一些雪花從畫面上方開始
            snowflake = Snowflake(x, y, self.width, self.height)
            self.snowflakes.append(snowflake)
    
    def update_snow(self, dt):
        if not self.is_snowing:
            return False
            
        self.canvas.clear()
        
        with self.canvas:
            for snowflake in self.snowflakes:
                snowflake.update(dt)
                
                # 設置雪花顏色和透明度
                Color(1, 1, 1, snowflake.alpha)
                
                # 繪製雪花
                Ellipse(
                    pos=(snowflake.x - snowflake.size/2, snowflake.y - snowflake.size/2),
                    size=(snowflake.size, snowflake.size)
                )
    
    def set_snowflake_count(self, count):
        self.snowflake_count = int(count)
        if self.is_snowing:
            self.stop_snow()
            self.start_snow()

class ControlPanel(BoxLayout):
    def __init__(self, snow_widget, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        self.size_hint_y = None
        self.height = 200
        self.spacing = 10
        self.padding = 20
        self.snow_widget = snow_widget
        
        # 標題
        title = Label(
            text='雪花效果控制',
            size_hint_y=None,
            height=30,
            font_size=18
        )
        self.add_widget(title)
        
        # 開始/停止按鈕
        self.toggle_button = Button(
            text='開始下雪',
            size_hint_y=None,
            height=50,
            font_size=16
        )
        self.toggle_button.bind(on_press=self.toggle_snow)
        self.add_widget(self.toggle_button)
        
        # 雪花數量控制
        density_label = Label(
            text='雪花數量: 100',
            size_hint_y=None,
            height=30
        )
        self.add_widget(density_label)
        
        density_slider = Slider(
            min=20,
            max=300,
            value=100,
            step=10,
            size_hint_y=None,
            height=30
        )
        density_slider.bind(value=lambda instance, value: self.on_density_change(value, density_label))
        self.add_widget(density_slider)
        
        # 關於按鈕
        about_button = Button(
            text='關於應用程式',
            size_hint_y=None,
            height=40,
            font_size=14
        )
        about_button.bind(on_press=self.show_about)
        self.add_widget(about_button)
    
    def toggle_snow(self, instance):
        if self.snow_widget.is_snowing:
            self.snow_widget.stop_snow()
            self.toggle_button.text = '開始下雪'
        else:
            self.snow_widget.start_snow()
            self.toggle_button.text = '停止下雪'
    
    def on_density_change(self, value, label):
        label.text = f'雪花數量: {int(value)}'
        self.snow_widget.set_snowflake_count(value)
    
    def show_about(self, instance):
        content = Label(
            text='雪花效果 v1.0\n\n'
                 '一個簡單的雪花動畫應用程式\n'
                 '使用 Kivy 開發\n\n'
                 '功能:\n'
                 '• 即時雪花動畫\n'
                 '• 可調整雪花數量\n'
                 '• 觸控友好界面',
            text_size=(300, None),
            halign='center'
        )
        
        popup = Popup(
            title='關於',
            content=content,
            size_hint=(0.8, 0.6),
            auto_dismiss=True
        )
        popup.open()

class MainLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = 'vertical'
        
        # 雪花動畫區域
        self.snow_widget = SnowWidget()
        self.add_widget(self.snow_widget)
        
        # 控制面板
        self.control_panel = ControlPanel(self.snow_widget)
        self.add_widget(self.control_panel)

class SnowApp(App):
    def build(self):
        # 設置窗口背景為深藍色
        Window.clearcolor = (0.1, 0.1, 0.3, 1)
        return MainLayout()
    
    def on_pause(self):
        # 當應用程式暫停時停止動畫以節省電池
        return True
    
    def on_resume(self):
        # 當應用程式恢復時可以重新開始動畫
        pass

if __name__ == '__main__':
    SnowApp().run()