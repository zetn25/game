import pygame, sys, random, os, math

# 游戏常量
# 替换原有分辨率设定代码，支持通过命令行参数调整分辨率
if len(sys.argv) >= 3:
    WIDTH = int(sys.argv[1])
    HEIGHT = int(sys.argv[2])
else:
    CUSTOM_WIDTH = int(os.getenv("SCREEN_WIDTH", 400))
    CUSTOM_HEIGHT = int(os.getenv("SCREEN_HEIGHT", 600))
    WIDTH, HEIGHT = CUSTOM_WIDTH, CUSTOM_HEIGHT

FPS = 60
CAR_WIDTH, CAR_HEIGHT = 40, 60
OBSTACLE_WIDTH, OBSTACLE_HEIGHT = 40, 60
SPEED = 200  # 每秒移动200像素

# 新增常量用于道路绘制
ROAD_WIDTH = 240
ROAD_COLOR = (40, 40, 40)  # 更深的道路颜色
GRASS_COLOR = (34, 139, 34)  # 更自然的草地颜色
LANE_COLOR = (255, 255, 255)
LANE_WIDTH = 5
LANE_DASH_LENGTH = 20
# 新增视觉效果常量
ROAD_EDGE_COLOR = (255, 255, 0)  # 道路边缘黄线
BACKGROUND_COLOR = (30, 144, 255)  # 天空蓝色背景
SHADOW_COLOR = (20, 20, 20)  # 阴影颜色
GLOW_COLOR = (255, 255, 100)  # 发光效果颜色

# 音效音量控制
SOUND_VOLUME = 0.5
MUSIC_VOLUME = 0.3

# 全局音效字典
sound_effects = {}

# 道具和障碍物常量
POWERUP_WIDTH, POWERUP_HEIGHT = 30, 30
POWERUP_COLORS = {
    'speed': (255, 215, 0),     # 金色 - 加速
    'shield': (0, 191, 255),    # 蓝色 - 护盾
    'slow': (50, 205, 50),      # 绿色 - 减速
    'multi': (255, 105, 180)    # 粉色 - 多倍分数
}

OBSTACLE_TYPES = {
    'car': {'color': (0, 0, 255), 'width': 40, 'height': 60},
    'truck': {'color': (139, 69, 19), 'width': 50, 'height': 80},
    'oil': {'color': (64, 64, 64), 'width': 25, 'height': 25}
}

# 音效设置
MASTER_VOLUME = 0.7
SOUND_VOLUME = 0.5
MUSIC_VOLUME = 0.3

# 添加固定虚拟分辨率（不随窗口调整变化）
VIRTUAL_WIDTH = 400
VIRTUAL_HEIGHT = 600

def init_game():
    """初始化游戏资源和状态，使用可调整大小窗口"""
    try:
        pygame.init()
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
        # 使用可调整大小窗口模式
        screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.RESIZABLE)
        pygame.display.set_caption("简易赛车游戏")
        return screen
    except pygame.error as e:
        print(f"pygame初始化错误: {e}")
        sys.exit(1)

def create_sound_effects():
    """创建简单的音效文件"""
    sounds = {}
    
    try:
        # 创建临时音效文件
        import tempfile
        import wave
        import struct
        
        # 创建引擎音效（低频持续音）
        def create_engine_sound():
            sample_rate = 22050
            duration = 0.5
            frequency = 100
            
            frames = []
            for i in range(int(sample_rate * duration)):
                wave_value = int(32767 * 0.3 * math.sin(2 * math.pi * frequency * i / sample_rate))
                frames.append(struct.pack('<h', wave_value))
            
            temp_file = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            with wave.open(temp_file.name, 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(sample_rate)
                wav_file.writeframes(b''.join(frames))
            
            return pygame.mixer.Sound(temp_file.name)
        
        # 创建碰撞音效（噪音爆炸）
        def create_crash_sound():
            sample_rate = 22050
            duration = 0.3
            
            frames = []
            for i in range(int(sample_rate * duration)):
                # 使用随机噪音和衰减
                amplitude = 0.8 * (1 - i / (sample_rate * duration))
                wave_value = int(32767 * amplitude * (random.random() * 2 - 1))
                frames.append(struct.pack('<h', wave_value))
            
            temp_file = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            with wave.open(temp_file.name, 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(sample_rate)
                wav_file.writeframes(b''.join(frames))
            
            return pygame.mixer.Sound(temp_file.name)
        
        # 创建得分音效（上升音调）
        def create_score_sound():
            sample_rate = 22050
            duration = 0.4
            start_freq = 440
            end_freq = 880
            
            frames = []
            for i in range(int(sample_rate * duration)):
                progress = i / (sample_rate * duration)
                frequency = start_freq + (end_freq - start_freq) * progress
                amplitude = 0.5 * (1 - progress * 0.5)
                wave_value = int(32767 * amplitude * math.sin(2 * math.pi * frequency * i / sample_rate))
                frames.append(struct.pack('<h', wave_value))
            
            temp_file = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            with wave.open(temp_file.name, 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(sample_rate)
                wav_file.writeframes(b''.join(frames))
            
            return pygame.mixer.Sound(temp_file.name)
        
        # 创建道具音效（和弦）
        def create_powerup_sound():
            sample_rate = 22050
            duration = 0.6
            frequencies = [523, 659, 784]  # C-E-G 和弦
            
            frames = []
            for i in range(int(sample_rate * duration)):
                wave_value = 0
                amplitude = 0.3 * (1 - i / (sample_rate * duration) * 0.3)
                for freq in frequencies:
                    wave_value += amplitude * math.sin(2 * math.pi * freq * i / sample_rate)
                
                wave_value = int(32767 * wave_value / len(frequencies))
                wave_value = max(-32767, min(32767, wave_value))
                frames.append(struct.pack('<h', wave_value))
            
            temp_file = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
            with wave.open(temp_file.name, 'wb') as wav_file:
                wav_file.setnchannels(1)
                wav_file.setsampwidth(2)
                wav_file.setframerate(sample_rate)
                wav_file.writeframes(b''.join(frames))
            
            return pygame.mixer.Sound(temp_file.name)
        
        print("正在创建音效...")
        sound_effects['engine'] = create_engine_sound()
        sound_effects['crash'] = create_crash_sound()
        sound_effects['score'] = create_score_sound()
        sound_effects['powerup'] = create_powerup_sound()
        
        # 设置音效音量
        for sound in sound_effects.values():
            if sound:
                sound.set_volume(SOUND_VOLUME)
        
        print("音效创建成功！")
        print(f"已创建音效: {list(sound_effects.keys())}")
        
    except Exception as e:
        print(f"音效创建失败，使用静音模式: {e}")
        sound_effects.update({
            'engine': None,
            'crash': None,
            'score': None,
            'powerup': None
        })
    
    return sound_effects

def create_background_music():
    """创建简单的背景音乐"""
    try:
        import tempfile
        import wave
        import struct
        
        sample_rate = 22050
        note_duration = 0.5
        
        # C大调音阶旋律
        melody = [261, 293, 329, 349, 392, 440, 493, 523,  # 上行
                 523, 493, 440, 392, 349, 329, 293, 261]  # 下行
        
        frames = []
        for note in melody * 2:  # 重复两次
            for i in range(int(sample_rate * note_duration)):
                # 主旋律
                main_wave = 0.4 * math.sin(2 * math.pi * note * i / sample_rate)
                # 和声（五度）
                harmony_wave = 0.2 * math.sin(2 * math.pi * note * 1.5 * i / sample_rate)
                # 低音（八度）
                bass_wave = 0.15 * math.sin(2 * math.pi * note * 0.5 * i / sample_rate)
                
                # 添加淡入淡出效果
                note_progress = i / (sample_rate * note_duration)
                if note_progress < 0.1:
                    envelope = note_progress / 0.1
                elif note_progress > 0.9:
                    envelope = (1 - note_progress) / 0.1
                else:
                    envelope = 1
                
                total_wave = (main_wave + harmony_wave + bass_wave) * envelope
                wave_value = int(32767 * total_wave)
                wave_value = max(-32767, min(32767, wave_value))
                frames.append(struct.pack('<h', wave_value))
        
        temp_file = tempfile.NamedTemporaryFile(suffix='.wav', delete=False)
        with wave.open(temp_file.name, 'wb') as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            wav_file.writeframes(b''.join(frames))
        
        print("背景音乐创建成功！")
        music = pygame.mixer.Sound(temp_file.name)
        music.set_volume(MUSIC_VOLUME)
        return music
        
    except Exception as e:
        print(f"背景音乐创建失败: {e}")
        return None

def create_car_icon(color=(255, 0, 0), add_glow=False):
    try:
        # 创建更大的画布用于发光效果
        canvas_size = (CAR_WIDTH + 10, CAR_HEIGHT + 10) if add_glow else (CAR_WIDTH, CAR_HEIGHT)
        car_surface = pygame.Surface(canvas_size, pygame.SRCALPHA)
        offset = 5 if add_glow else 0
        
        # 添加发光效果
        if add_glow:
            for i in range(3):
                glow_alpha = 50 - i * 15
                glow_color = (*GLOW_COLOR, glow_alpha)
                glow_surface = pygame.Surface((CAR_WIDTH + i * 4, CAR_HEIGHT + i * 4), pygame.SRCALPHA)
                pygame.draw.rect(glow_surface, glow_color, (0, 0, CAR_WIDTH + i * 4, CAR_HEIGHT + i * 4), border_radius=8)
                car_surface.blit(glow_surface, (offset - i * 2, offset - i * 2))
        
        # 车身阴影（稍微偏移）
        shadow_rect = (offset + 2, offset + 17, CAR_WIDTH-16, CAR_HEIGHT-20)
        pygame.draw.rect(car_surface, SHADOW_COLOR, shadow_rect, border_radius=5)
        
        # 主车身（带圆角）
        main_rect = (offset + 8, offset + 15, CAR_WIDTH-16, CAR_HEIGHT-20)
        pygame.draw.rect(car_surface, color, main_rect, border_radius=5)
        
        # 车身渐变效果
        for i in range(3):
            grad_color = (min(color[0]+20-i*7, 255), min(color[1]+20-i*7, 255), min(color[2]+20-i*7, 255))
            grad_rect = (offset + 8, offset + 15 + i*2, CAR_WIDTH-16, 4)
            pygame.draw.rect(car_surface, grad_color, grad_rect)
        
        # 修正车顶颜色，确保不低于0
        roof_color = (max(color[0]-40, 0), max(color[1]-40, 0), max(color[2]-40, 0))
        # 车顶（带圆角）
        roof_points = [
            (offset + 12, offset + CAR_HEIGHT//2), 
            (offset + CAR_WIDTH-12, offset + CAR_HEIGHT//2),
            (offset + CAR_WIDTH-15, offset + CAR_HEIGHT//3),
            (offset + 15, offset + CAR_HEIGHT//3)
        ]
        pygame.draw.polygon(car_surface, roof_color, roof_points)
        
        # 车窗（带反光效果）
        window_rect = (offset + 12, offset + CAR_HEIGHT//3+2, CAR_WIDTH-24, CAR_HEIGHT//4)
        pygame.draw.rect(car_surface, (100, 200, 255), window_rect, border_radius=3)
        # 车窗反光
        reflection_rect = (offset + 14, offset + CAR_HEIGHT//3+3, CAR_WIDTH-28, 3)
        pygame.draw.rect(car_surface, (200, 230, 255), reflection_rect)
        
        # 改进的车轮设计
        wheel_color = (30, 30, 30)
        rim_color = (150, 150, 150)
        # 左轮
        pygame.draw.ellipse(car_surface, wheel_color, (offset + 5, offset + CAR_HEIGHT-15, 12, 10))
        pygame.draw.ellipse(car_surface, rim_color, (offset + 7, offset + CAR_HEIGHT-13, 8, 6))
        # 右轮
        pygame.draw.ellipse(car_surface, wheel_color, (offset + CAR_WIDTH-17, offset + CAR_HEIGHT-15, 12, 10))
        pygame.draw.ellipse(car_surface, rim_color, (offset + CAR_WIDTH-15, offset + CAR_HEIGHT-13, 8, 6))
        
        # 添加车灯
        if color[0] > 200:  # 如果是红色系车辆（玩家）
            # 前车灯
            pygame.draw.circle(car_surface, (255, 255, 200), (offset + 10, offset + 8), 3)
            pygame.draw.circle(car_surface, (255, 255, 200), (offset + CAR_WIDTH-10, offset + 8), 3)
        else:  # 障碍车辆
            # 尾灯
            pygame.draw.circle(car_surface, (255, 50, 50), (offset + 10, offset + CAR_HEIGHT-8), 2)
            pygame.draw.circle(car_surface, (255, 50, 50), (offset + CAR_WIDTH-10, offset + CAR_HEIGHT-8), 2)
        
        return car_surface
    except pygame.error as e:
        print(f"创建车辆图标错误: {e}")
        # 创建一个简单的替代图标
        backup_surface = pygame.Surface((CAR_WIDTH, CAR_HEIGHT))
        backup_surface.fill(color)
        return backup_surface

def show_game_over(screen, score, high_score=0):
    """显示游戏结束画面，增强视觉效果"""
    # 获取当前窗口尺寸
    WIDTH, HEIGHT = screen.get_size()
    
    # 创建半透明遮罩
    overlay = pygame.Surface((WIDTH, HEIGHT))
    overlay.set_alpha(180)
    overlay.fill((0, 0, 0))
    screen.blit(overlay, (0, 0))
    
    # 字体设置
    title_font = pygame.font.SysFont(None, 72)
    text_font = pygame.font.SysFont(None, 48)
    small_font = pygame.font.SysFont(None, 36)
    
    # 游戏结束标题（带阴影效果）
    shadow_text = title_font.render('GAME OVER', True, (100, 0, 0))
    game_over_text = title_font.render('GAME OVER', True, (255, 50, 50))
    
    # 分数显示
    score_text = text_font.render(f'Final Score: {score}', True, (255, 255, 255))
    
    # 最高分显示
    if score > high_score:
        high_score_text = text_font.render('NEW RECORD!', True, (255, 215, 0))
    else:
        high_score_text = text_font.render(f'High Score: {high_score}', True, (200, 200, 200))
    
    # 操作提示
    restart_text = small_font.render('Press SPACE to restart', True, (150, 255, 150))
    quit_text = small_font.render('Press ESC to return to menu', True, (255, 150, 150))
    
    # 计算位置并绘制
    y_start = HEIGHT // 4
    
    # 阴影效果
    screen.blit(shadow_text, (WIDTH//2 - shadow_text.get_width()//2 + 3, y_start + 3))
    screen.blit(game_over_text, (WIDTH//2 - game_over_text.get_width()//2, y_start))
    
    screen.blit(score_text, (WIDTH//2 - score_text.get_width()//2, y_start + 100))
    screen.blit(high_score_text, (WIDTH//2 - high_score_text.get_width()//2, y_start + 150))
    screen.blit(restart_text, (WIDTH//2 - restart_text.get_width()//2, y_start + 220))
    screen.blit(quit_text, (WIDTH//2 - quit_text.get_width()//2, y_start + 260))
    
    pygame.display.flip()

def reset_game():
    """重置游戏状态"""
    return {
        'running': True,
        'score': 0,
        'base_speed': SPEED,
        'current_speed': SPEED,
        'game_over': False,
        'road_offset': 0,  # 道路滚动偏移
        'particle_effects': [],  # 粒子效果列表
        'boost_active': False,  # 加速状态
        'boost_timer': 0,  # 加速计时器
        'powerups': [],  # 道具列表
        'shield_active': False,  # 护盾状态
        'shield_timer': 0,  # 护盾计时器
        'score_multiplier': 1,  # 分数倍数
        'multiplier_timer': 0,  # 分数倍数计时器
        'slow_active': False,  # 减速状态
        'slow_timer': 0  # 减速计时器
    }

def load_high_score():
    """加载最高分"""
    try:
        with open('high_score.txt', 'r') as f:
            return int(f.read().strip())
    except:
        return 0

def save_high_score(score):
    """保存最高分"""
    try:
        with open('high_score.txt', 'w') as f:
            f.write(str(score))
    except:
        pass

def create_particle_effect(x, y, color=(255, 255, 0)):
    """创建粒子效果"""
    return {
        'x': x,
        'y': y,
        'vx': random.uniform(-50, 50),
        'vy': random.uniform(-100, -50),
        'life': 30,
        'color': color,
        'size': random.randint(2, 5)
    }

def update_particles(particles, dt):
    """更新粒子效果"""
    for particle in particles[:]:
        particle['x'] += particle['vx'] * dt
        particle['y'] += particle['vy'] * dt
        particle['life'] -= 1
        if particle['life'] <= 0:
            particles.remove(particle)

def show_main_menu(screen):
    """显示主菜单"""
    WIDTH, HEIGHT = screen.get_size()
    menu_active = True
    selected_option = 0
    options = ["Start Game", "Settings", "Exit"]
    
    title_font = pygame.font.SysFont(None, 72)
    option_font = pygame.font.SysFont(None, 48)
    
    while menu_active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected_option = (selected_option - 1) % len(options)
                    play_sound('engine', 0.2)  # 轻微的导航音效
                elif event.key == pygame.K_DOWN:
                    selected_option = (selected_option + 1) % len(options)
                    play_sound('engine', 0.2)  # 轻微的导航音效
                elif event.key == pygame.K_RETURN:
                    play_sound('score', 0.3)  # 选择音效
                    if selected_option == 0:
                        return 'start'
                    elif selected_option == 1:
                        return 'settings'
                    elif selected_option == 2:
                        return 'quit'
        
        # 绘制菜单
        screen.fill((20, 20, 40))
        
        # 标题
        title_text = title_font.render("Racing Game", True, (255, 255, 255))
        screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, HEIGHT//4))
        
        # 选项
        for i, option in enumerate(options):
            color = (255, 255, 0) if i == selected_option else (255, 255, 255)
            option_text = option_font.render(option, True, color)
            y_pos = HEIGHT//2 + i * 60
            screen.blit(option_text, (WIDTH//2 - option_text.get_width()//2, y_pos))
        
        # 控制提示
        help_font = pygame.font.SysFont(None, 24)
        help_text = help_font.render("Use Arrow Keys to select, Enter to confirm", True, (200, 200, 200))
        screen.blit(help_text, (WIDTH//2 - help_text.get_width()//2, HEIGHT - 50))
        
        pygame.display.flip()
        pygame.time.wait(50)
    
    return 'quit'

def show_settings_menu(screen):
    """显示设置菜单"""
    global FPS, SOUND_VOLUME, MUSIC_VOLUME
    WIDTH, HEIGHT = screen.get_size()
    settings_active = True
    selected_option = 0
    fps_options = [30, 60, 120]
    current_fps_index = fps_options.index(FPS) if FPS in fps_options else 1
    
    options = ["FPS Setting", "Sound Volume", "Music Volume", "Back"]
    option_font = pygame.font.SysFont(None, 48)
    small_font = pygame.font.SysFont(None, 36)
    
    while settings_active:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return 'quit'
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected_option = (selected_option - 1) % len(options)
                elif event.key == pygame.K_DOWN:
                    selected_option = (selected_option + 1) % len(options)
                elif event.key == pygame.K_LEFT:
                    if selected_option == 0:  # FPS
                        current_fps_index = (current_fps_index - 1) % len(fps_options)
                        FPS = fps_options[current_fps_index]
                    elif selected_option == 1:  # Sound Volume
                        SOUND_VOLUME = max(0.0, SOUND_VOLUME - 0.1)
                    elif selected_option == 2:  # Music Volume
                        MUSIC_VOLUME = max(0.0, MUSIC_VOLUME - 0.1)
                elif event.key == pygame.K_RIGHT:
                    if selected_option == 0:  # FPS
                        current_fps_index = (current_fps_index + 1) % len(fps_options)
                        FPS = fps_options[current_fps_index]
                    elif selected_option == 1:  # Sound Volume
                        SOUND_VOLUME = min(1.0, SOUND_VOLUME + 0.1)
                    elif selected_option == 2:  # Music Volume
                        MUSIC_VOLUME = min(1.0, MUSIC_VOLUME + 0.1)
                elif event.key == pygame.K_RETURN:
                    if selected_option == 3:
                        return 'back'
                elif event.key == pygame.K_ESCAPE:
                    return 'back'
        
        # 绘制设置菜单
        screen.fill((20, 20, 40))
        
        title_text = option_font.render("Game Settings", True, (255, 255, 255))
        screen.blit(title_text, (WIDTH//2 - title_text.get_width()//2, HEIGHT//4))
        
        # FPS设置
        color = (255, 255, 0) if selected_option == 0 else (255, 255, 255)
        fps_text = small_font.render(f"FPS: < {FPS} >", True, color)
        screen.blit(fps_text, (WIDTH//2 - fps_text.get_width()//2, HEIGHT//2 - 60))
        
        # 音效音量设置
        color = (255, 255, 0) if selected_option == 1 else (255, 255, 255)
        sound_text = small_font.render(f"Sound Volume: < {int(SOUND_VOLUME * 100)}% >", True, color)
        screen.blit(sound_text, (WIDTH//2 - sound_text.get_width()//2, HEIGHT//2 - 20))
        
        # 音乐音量设置
        color = (255, 255, 0) if selected_option == 2 else (255, 255, 255)
        music_text = small_font.render(f"Music Volume: < {int(MUSIC_VOLUME * 100)}% >", True, color)
        screen.blit(music_text, (WIDTH//2 - music_text.get_width()//2, HEIGHT//2 + 20))
        
        # 返回选项
        color = (255, 255, 0) if selected_option == 3 else (255, 255, 255)
        back_text = small_font.render("Back", True, color)
        screen.blit(back_text, (WIDTH//2 - back_text.get_width()//2, HEIGHT//2 + 80))
        
        # 控制提示
        help_font = pygame.font.SysFont(None, 24)
        help_text = help_font.render("Left/Right to adjust, Up/Down to select, Enter to confirm", True, (200, 200, 200))
        screen.blit(help_text, (WIDTH//2 - help_text.get_width()//2, HEIGHT - 50))
        
        pygame.display.flip()
        pygame.time.wait(50)
    
def play_sound(sound_name, volume_override=None):
    """安全播放音效"""
    global sound_effects
    
    # 如果传入的是字符串，从字典中获取sound对象
    if isinstance(sound_name, str):
        sound = sound_effects.get(sound_name)
    else:
        sound = sound_name
    
    if sound:
        try:
            volume = volume_override if volume_override is not None else SOUND_VOLUME
            sound.set_volume(volume)
            sound.play()
        except Exception as e:
            print(f"音效播放失败: {e}")
    else:
        print(f"音效 '{sound_name}' 不存在或为空")

def update_music_volume(music_channel):
    """更新背景音乐音量"""
    if music_channel:
        try:
            music_channel.set_volume(MUSIC_VOLUME)
        except:
            pass

def draw_particles(surface, particles):
    """绘制粒子效果"""
    for particle in particles:
        alpha = int(255 * particle['life'] / 30)
        if alpha > 0:
            color = (*particle['color'], alpha)
            particle_surface = pygame.Surface((particle['size']*2, particle['size']*2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, color, (particle['size'], particle['size']), particle['size'])
            surface.blit(particle_surface, (particle['x'], particle['y']))
    """绘制粒子效果"""
    for particle in particles:
        alpha = int(255 * particle['life'] / 30)
        if alpha > 0:
            color = (*particle['color'], alpha)
            particle_surface = pygame.Surface((particle['size']*2, particle['size']*2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, color, (particle['size'], particle['size']), particle['size'])
            surface.blit(particle_surface, (particle['x'], particle['y']))
    """绘制粒子效果"""
    for particle in particles:
        alpha = int(255 * particle['life'] / 30)
        if alpha > 0:
            color = (*particle['color'], alpha)
            particle_surface = pygame.Surface((particle['size']*2, particle['size']*2), pygame.SRCALPHA)
            pygame.draw.circle(particle_surface, color, (particle['size'], particle['size']), particle['size'])
            surface.blit(particle_surface, (particle['x'], particle['y']))

def create_powerup(powerup_type, x, y):
    """创建道具"""
    return {
        'type': powerup_type,
        'rect': pygame.Rect(x, y, POWERUP_WIDTH, POWERUP_HEIGHT),
        'rotation': 0
    }

def create_obstacle(obstacle_type, x, y):
    """创建障碍物"""
    obs_data = OBSTACLE_TYPES[obstacle_type]
    return {
        'type': obstacle_type,
        'rect': pygame.Rect(x, y, obs_data['width'], obs_data['height']),
        'color': obs_data['color']
    }

def create_powerup_icon(powerup_type):
    """创建道具图标"""
    surface = pygame.Surface((POWERUP_WIDTH, POWERUP_HEIGHT), pygame.SRCALPHA)
    color = POWERUP_COLORS[powerup_type]
    
    # 绘制发光外环
    for i in range(3):
        glow_alpha = 100 - i * 30
        glow_color = (*color, glow_alpha)
        glow_surface = pygame.Surface((POWERUP_WIDTH + i * 4, POWERUP_HEIGHT + i * 4), pygame.SRCALPHA)
        pygame.draw.circle(glow_surface, glow_color, 
                          (POWERUP_WIDTH//2 + i*2, POWERUP_HEIGHT//2 + i*2), 
                          POWERUP_WIDTH//2 + i*2)
        surface.blit(glow_surface, (-i*2, -i*2))
    
    # 主体
    pygame.draw.circle(surface, color, (POWERUP_WIDTH//2, POWERUP_HEIGHT//2), POWERUP_WIDTH//2 - 3)
    pygame.draw.circle(surface, (255, 255, 255), (POWERUP_WIDTH//2, POWERUP_HEIGHT//2), POWERUP_WIDTH//2 - 3, 3)
    
    # 道具图标
    if powerup_type == 'speed':
        pygame.draw.polygon(surface, (255, 255, 255), [
            (POWERUP_WIDTH//2 - 6, POWERUP_HEIGHT//2 + 6),
            (POWERUP_WIDTH//2 + 6, POWERUP_HEIGHT//2),
            (POWERUP_WIDTH//2 - 6, POWERUP_HEIGHT//2 - 6)
        ])
    elif powerup_type == 'shield':
        pygame.draw.rect(surface, (255, 255, 255), 
                        (POWERUP_WIDTH//2 - 8, POWERUP_HEIGHT//2 - 6, 16, 12), 2)
    elif powerup_type == 'slow':
        pygame.draw.circle(surface, (255, 255, 255), 
                          (POWERUP_WIDTH//2, POWERUP_HEIGHT//2), 6, 2)
        pygame.draw.line(surface, (255, 255, 255),
                        (POWERUP_WIDTH//2, POWERUP_HEIGHT//2 - 4),
                        (POWERUP_WIDTH//2, POWERUP_HEIGHT//2 + 4), 2)
    elif powerup_type == 'multi':
        font = pygame.font.SysFont(None, 20)
        text = font.render('x2', True, (255, 255, 255))
        surface.blit(text, (POWERUP_WIDTH//2 - text.get_width()//2, POWERUP_HEIGHT//2 - text.get_height()//2))
    
    return surface

def create_obstacle_icon(obstacle_type):
    """创建障碍物图标"""
    obs_data = OBSTACLE_TYPES[obstacle_type]
    surface = pygame.Surface((obs_data['width'], obs_data['height']), pygame.SRCALPHA)
    
    if obstacle_type == 'truck':
        # 卡车设计
        color = obs_data['color']
        # 车身
        pygame.draw.rect(surface, color, (5, 10, obs_data['width']-10, obs_data['height']-15), border_radius=3)
        # 驾驶室
        pygame.draw.rect(surface, (color[0]+20, color[1]+20, color[2]+20), 
                        (8, 10, obs_data['width']-16, obs_data['height']//3), border_radius=3)
        # 车轮
        pygame.draw.circle(surface, (30, 30, 30), (12, obs_data['height']-8), 6)
        pygame.draw.circle(surface, (30, 30, 30), (obs_data['width']-12, obs_data['height']-8), 6)
        # 车灯
        pygame.draw.circle(surface, (255, 50, 50), (10, obs_data['height']-5), 2)
        pygame.draw.circle(surface, (255, 50, 50), (obs_data['width']-10, obs_data['height']-5), 2)
    
    elif obstacle_type == 'oil':
        # 油污设计
        color = obs_data['color']
        # 不规则油污形状
        points = [
            (obs_data['width']//2, 3),
            (obs_data['width']-3, obs_data['height']//3),
            (obs_data['width']-2, obs_data['height']-3),
            (obs_data['width']//3, obs_data['height']-2),
            (3, obs_data['height']//2),
            (obs_data['width']//4, obs_data['height']//4)
        ]
        pygame.draw.polygon(surface, color, points)
        # 添加光泽效果
        pygame.draw.polygon(surface, (color[0]+40, color[1]+40, color[2]+40), points, 2)
    
    else:  # 普通车辆
        return create_car_icon(obs_data['color'])
    
    return surface

def main():
    global WIDTH, HEIGHT, FPS  # 允许修改全局窗口尺寸，但虚拟分辨率保持不变
    print("初始化游戏...")
    screen = init_game()
    if not screen:
        print("游戏初始化失败")
        return
    
    # 创建音效系统
    create_sound_effects()
    
    print("游戏初始化成功，进入主菜单...")
    # 主菜单循环
    while True:
        menu_result = show_main_menu(screen)
        if menu_result == 'quit':
            break
        elif menu_result == 'settings':
            settings_result = show_settings_menu(screen)
            if settings_result == 'quit':
                break
        elif menu_result == 'start':
            # 开始游戏
            print("开始游戏...")
            run_game(screen)
    
    print("退出游戏...")
    pygame.quit()
    sys.exit()

def run_game(screen):
    """运行游戏主循环"""
    global WIDTH, HEIGHT
    
    clock = pygame.time.Clock()
    fps_counter = 0
    fps_timer = 0
    current_fps = 0
    
    # 播放背景音乐（如果可用）
    # 注意：这里可以添加背景音乐逻辑
    
    # 使用固定虚拟分辨率构建游戏画布，始终保持VIRTUAL_WIDTH x VIRTUAL_HEIGHT
    game_surface = pygame.Surface((VIRTUAL_WIDTH, VIRTUAL_HEIGHT))
    
    try:
        player_car = create_car_icon((255, 0, 0), add_glow=True)  # 玩家车辆带发光效果
        obstacle_car = create_car_icon((0, 0, 255))
        obstacle_truck = create_obstacle_icon('truck')
        obstacle_oil = create_obstacle_icon('oil')
        
        # 创建道具图标
        powerup_icons = {}
        for ptype in POWERUP_COLORS:
            powerup_icons[ptype] = create_powerup_icon(ptype)
        
        # 使用像素级碰撞检测，生成玩家和障碍物的 mask
        player_mask = pygame.mask.from_surface(player_car)
        obstacle_mask = pygame.mask.from_surface(obstacle_car)
    except Exception as e:
        print(f"初始化错误: {e}")
        return

    game_active = True
    high_score = load_high_score()  # 加载最高分
    
    while game_active:
        game_state = reset_game()
        # 使用虚拟分辨率计算道路宽度（例如占虚拟宽度60%）
        road_width_virtual = int(VIRTUAL_WIDTH * 0.6)
        car = pygame.Rect(VIRTUAL_WIDTH // 2 - CAR_WIDTH // 2, VIRTUAL_HEIGHT - CAR_HEIGHT - 10, CAR_WIDTH, CAR_HEIGHT)
        
        # 增强控制系统变量
        car_velocity_x = 0  # 水平速度
        max_velocity = 300  # 最大速度
        acceleration = 800  # 加速度
        friction = 0.85  # 摩擦力
        
        obstacles = []
        obstacle_timer = 0
        powerup_timer = 0
        volume_update_timer = 0  # 用于定期更新音量
        
        while game_state['running']:
            dt = clock.tick(FPS) / 1000.0
            
            # FPS计算
            fps_counter += 1
            fps_timer += dt
            if fps_timer >= 1.0:
                current_fps = int(fps_counter / fps_timer)
                fps_counter = 0
                fps_timer = 0
            
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return  # 返回到主菜单
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        return  # ESC键返回主菜单
                elif event.type == pygame.VIDEORESIZE:
                    new_size = event.size
                    if new_size != screen.get_size():
                        WIDTH, HEIGHT = new_size
                        screen = pygame.display.set_mode(new_size, pygame.RESIZABLE)
            
            if game_state['game_over']:
                # 更新最高分
                if game_state['score'] > high_score:
                    high_score = game_state['score']
                    save_high_score(high_score)
                
                show_game_over(screen, game_state['score'], high_score)
                restart = False
                waiting = True
                while waiting:
                    pygame.time.wait(50)  # 稍作等待以防过高CPU占用
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            return  # 退出游戏
                        elif event.type == pygame.KEYDOWN:
                            if event.key == pygame.K_SPACE:
                                restart = True
                                waiting = False
                            elif event.key == pygame.K_ESCAPE:
                                return  # 返回主菜单
                if restart:
                    break
                continue
            
            game_state['current_speed'] = game_state['base_speed'] * (1 + game_state['score'] / 30.0)
            
            # 应用减速效果
            if game_state['slow_active']:
                game_state['current_speed'] *= 0.5
                game_state['slow_timer'] -= 1
                if game_state['slow_timer'] <= 0:
                    game_state['slow_active'] = False
            
            game_state['road_offset'] += game_state['current_speed'] * dt

            # 改进的车辆控制系统
            keys = pygame.key.get_pressed()
            
            # 水平移动控制（加速度系统）
            engine_sound_played = False
            if keys[pygame.K_LEFT]:
                car_velocity_x -= acceleration * dt
                if not engine_sound_played:
                    play_sound('engine', 0.2)  # 轻微的引擎声
                    engine_sound_played = True
            elif keys[pygame.K_RIGHT]:
                car_velocity_x += acceleration * dt
                if not engine_sound_played:
                    play_sound('engine', 0.2)  # 轻微的引擎声
                    engine_sound_played = True
            else:
                car_velocity_x *= friction  # 应用摩擦力
            
            # 限制最大速度
            car_velocity_x = max(-max_velocity, min(max_velocity, car_velocity_x))
            
            # 应用速度并检查边界
            new_x = car.x + car_velocity_x * dt
            road_left = (VIRTUAL_WIDTH - road_width_virtual) // 2
            road_right = (VIRTUAL_WIDTH + road_width_virtual) // 2 - CAR_WIDTH
            
            if road_left <= new_x <= road_right:
                car.x = new_x
            else:
                # 触碰边界时减速
                car_velocity_x *= 0.3
                if new_x < road_left:
                    car.x = road_left
                else:
                    car.x = road_right
            
            # 加速功能（按SHIFT）
            if keys[pygame.K_LSHIFT] or keys[pygame.K_RSHIFT]:
                if not game_state['boost_active']:
                    game_state['boost_active'] = True
                    game_state['boost_timer'] = 120  # 2秒加速
                    # 添加加速粒子效果
                    for _ in range(5):
                        particle = create_particle_effect(
                            car.x + CAR_WIDTH//2, 
                            car.y + CAR_HEIGHT, 
                            (0, 255, 255)
                        )
                        game_state['particle_effects'].append(particle)
            
            # 更新加速状态
            if game_state['boost_active']:
                game_state['boost_timer'] -= 1
                if game_state['boost_timer'] <= 0:
                    game_state['boost_active'] = False
                else:
                    # 加速期间增加移动速度
                    car_velocity_x *= 1.5
            
            # 更新道具状态
            if game_state['shield_active']:
                game_state['shield_timer'] -= 1
                if game_state['shield_timer'] <= 0:
                    game_state['shield_active'] = False
            
            if game_state['multiplier_timer'] > 0:
                game_state['multiplier_timer'] -= 1
                if game_state['multiplier_timer'] <= 0:
                    game_state['score_multiplier'] = 1
            
            # 生成障碍物
            obstacle_timer += 1
            spawn_rate = max(20, 60 - game_state['score'] // 5)  # 随分数增加难度
            if obstacle_timer > spawn_rate:
                x = random.randint(road_left, road_right - 50)
                # 随机选择障碍物类型
                obstacle_type = random.choice(['car', 'car', 'truck', 'oil'])  # 车辆更常见
                obstacles.append(create_obstacle(obstacle_type, x, -OBSTACLE_HEIGHT))
                obstacle_timer = 0
            
            # 生成道具
            powerup_timer += 1
            if powerup_timer > 300:  # 5秒生成一个道具
                if random.random() < 0.3:  # 30%概率生成道具
                    x = random.randint(road_left, road_right - POWERUP_WIDTH)
                    powerup_type = random.choice(list(POWERUP_COLORS.keys()))
                    game_state['powerups'].append(create_powerup(powerup_type, x, -POWERUP_HEIGHT))
                powerup_timer = 0
            
            # 更新和检测障碍物碰撞
            for ob in obstacles[:]:
                ob['rect'].y += game_state['current_speed'] * dt
                
                # 碰撞检测
                if car.colliderect(ob['rect']):
                    if ob['type'] == 'oil':
                        # 油污导致滑行
                        car_velocity_x += random.uniform(-200, 200)
                        obstacles.remove(ob)
                        # 添加滑行粒子效果
                        for _ in range(8):
                            particle = create_particle_effect(
                                car.x + CAR_WIDTH//2, 
                                car.y + CAR_HEIGHT//2, 
                                (100, 100, 100)
                            )
                            game_state['particle_effects'].append(particle)
                    elif not game_state['shield_active']:
                        # 普通碰撞
                        play_sound('crash')
                        for _ in range(10):
                            particle = create_particle_effect(
                                car.x + CAR_WIDTH//2, 
                                car.y + CAR_HEIGHT//2, 
                                (255, 100, 0)
                            )
                            game_state['particle_effects'].append(particle)
                        game_state['game_over'] = True
                        break
                    else:
                        # 护盾吸收伤害
                        obstacles.remove(ob)
                        game_state['shield_active'] = False
                        play_sound('crash')  # 护盾破碎音效
                        for _ in range(5):
                            particle = create_particle_effect(
                                car.x + CAR_WIDTH//2, 
                                car.y + CAR_HEIGHT//2, 
                                (0, 191, 255)
                            )
                            game_state['particle_effects'].append(particle)
            
                if ob['rect'].top > VIRTUAL_HEIGHT:
                    obstacles.remove(ob)
                    game_state['score'] += game_state['score_multiplier']
                    # 播放得分音效
                    play_sound('score')
                    # 添加得分粒子效果
                    for _ in range(3):
                        particle = create_particle_effect(
                            car.x + CAR_WIDTH//2, 
                            car.y, 
                            (0, 255, 0)
                        )
                        game_state['particle_effects'].append(particle)
            
            # 更新和检测道具碰撞
            for powerup in game_state['powerups'][:]:
                powerup['rect'].y += game_state['current_speed'] * dt
                powerup['rotation'] += 2  # 旋转效果
                
                if car.colliderect(powerup['rect']):
                    ptype = powerup['type']
                    game_state['powerups'].remove(powerup)
                    
                    # 应用道具效果
                    if ptype == 'speed':
                        game_state['boost_active'] = True
                        game_state['boost_timer'] = 180
                    elif ptype == 'shield':
                        game_state['shield_active'] = True
                        game_state['shield_timer'] = 300
                    elif ptype == 'slow':
                        game_state['slow_active'] = True
                        game_state['slow_timer'] = 180
                    elif ptype == 'multi':
                        game_state['score_multiplier'] = 2
                        game_state['multiplier_timer'] = 300
                    
                    # 播放道具音效
                    play_sound('powerup')
                    
                    # 添加道具获得粒子效果
                    for _ in range(8):
                        particle = create_particle_effect(
                            powerup['rect'].centerx, 
                            powerup['rect'].centery, 
                            POWERUP_COLORS[ptype]
                        )
                        game_state['particle_effects'].append(particle)
                
                elif powerup['rect'].top > VIRTUAL_HEIGHT:
                    game_state['powerups'].remove(powerup)
            
            # 更新粒子效果
            update_particles(game_state['particle_effects'], dt)
            
            # 定期更新音量设置
            volume_update_timer += 1
            if volume_update_timer > 60:  # 每秒更新一次
                # update_music_volume(music_channel)  # 暂时禁用
                volume_update_timer = 0
            
            if not game_state['game_over']:
                # 绘制所有内容到虚拟画布
                # 渐变背景
                for y in range(VIRTUAL_HEIGHT):
                    color_ratio = y / VIRTUAL_HEIGHT
                    r = int(BACKGROUND_COLOR[0] * (1 - color_ratio * 0.3))
                    g = int(BACKGROUND_COLOR[1] * (1 - color_ratio * 0.3))
                    b = int(BACKGROUND_COLOR[2] * (1 - color_ratio * 0.2))
                    pygame.draw.line(game_surface, (r, g, b), (0, y), (VIRTUAL_WIDTH, y))
                
                # 绘制草地
                grass_left = pygame.Rect(0, 0, (VIRTUAL_WIDTH - road_width_virtual) // 2, VIRTUAL_HEIGHT)
                grass_right = pygame.Rect((VIRTUAL_WIDTH + road_width_virtual) // 2, 0, (VIRTUAL_WIDTH - road_width_virtual) // 2, VIRTUAL_HEIGHT)
                pygame.draw.rect(game_surface, GRASS_COLOR, grass_left)
                pygame.draw.rect(game_surface, GRASS_COLOR, grass_right)
                
                # 绘制道路
                road_rect = pygame.Rect((VIRTUAL_WIDTH - road_width_virtual) // 2, 0, road_width_virtual, VIRTUAL_HEIGHT)
                pygame.draw.rect(game_surface, ROAD_COLOR, road_rect)
                
                # 绘制道路边缘线
                left_edge = (VIRTUAL_WIDTH - road_width_virtual) // 2
                right_edge = (VIRTUAL_WIDTH + road_width_virtual) // 2
                pygame.draw.line(game_surface, ROAD_EDGE_COLOR, (left_edge, 0), (left_edge, VIRTUAL_HEIGHT), 3)
                pygame.draw.line(game_surface, ROAD_EDGE_COLOR, (right_edge, 0), (right_edge, VIRTUAL_HEIGHT), 3)
                
                # 绘制中央虚线（动态滚动）
                dash_offset = int(game_state['road_offset']) % (LANE_DASH_LENGTH * 2)
                for y in range(-dash_offset, VIRTUAL_HEIGHT, LANE_DASH_LENGTH * 2):
                    if y + LANE_DASH_LENGTH > 0:
                        pygame.draw.line(game_surface, LANE_COLOR, 
                                       (VIRTUAL_WIDTH // 2, y), 
                                       (VIRTUAL_WIDTH // 2, y + LANE_DASH_LENGTH), LANE_WIDTH)
                
                # 绘制车辆
                game_surface.blit(player_car, (car.x - 5, car.y - 5))  # 偏移以适应发光效果
                
                # 绘制护盾效果
                if game_state['shield_active']:
                    shield_alpha = int(100 + 50 * math.sin(pygame.time.get_ticks() * 0.01))
                    shield_surface = pygame.Surface((CAR_WIDTH + 20, CAR_HEIGHT + 20), pygame.SRCALPHA)
                    shield_color = (*POWERUP_COLORS['shield'], shield_alpha)
                    pygame.draw.ellipse(shield_surface, shield_color, (0, 0, CAR_WIDTH + 20, CAR_HEIGHT + 20))
                    game_surface.blit(shield_surface, (car.x - 10, car.y - 10))
                
                # 绘制障碍物
                for ob in obstacles:
                    if ob['type'] == 'car':
                        game_surface.blit(obstacle_car, ob['rect'])
                    elif ob['type'] == 'truck':
                        game_surface.blit(obstacle_truck, ob['rect'])
                    elif ob['type'] == 'oil':
                        game_surface.blit(obstacle_oil, ob['rect'])
                
                # 绘制道具
                for powerup in game_state['powerups']:
                    # 旋转道具图标
                    rotated_icon = pygame.transform.rotate(powerup_icons[powerup['type']], powerup['rotation'])
                    game_surface.blit(rotated_icon, powerup['rect'])
                
                # 绘制粒子效果
                draw_particles(game_surface, game_state['particle_effects'])
                
                # 绘制UI
                font = pygame.font.SysFont(None, 36)
                small_font = pygame.font.SysFont(None, 24)
                
                score_text = font.render(f"Score: {game_state['score']}", True, (255, 255, 255))
                high_score_text = font.render(f"High Score: {high_score}", True, (255, 215, 0))
                
                # FPS显示
                fps_text = small_font.render(f"FPS: {current_fps}", True, (200, 200, 200))
                
                # UI背景
                ui_height = 170 if any([game_state['boost_active'], game_state['shield_active'], 
                                       game_state['score_multiplier'] > 1, game_state['slow_active']]) else 100
                ui_bg = pygame.Surface((200, ui_height), pygame.SRCALPHA)
                ui_bg.fill((0, 0, 0, 120))
                game_surface.blit(ui_bg, (10, 10))
                
                game_surface.blit(score_text, (15, 15))
                game_surface.blit(high_score_text, (15, 50))
                game_surface.blit(fps_text, (15, 75))
                
                # 道具状态显示
                status_y = 100
                if game_state['boost_active']:
                    boost_text = small_font.render("BOOST!", True, (0, 255, 255))
                    game_surface.blit(boost_text, (15, status_y))
                    status_y += 25
                
                if game_state['shield_active']:
                    shield_text = small_font.render("SHIELD", True, (0, 191, 255))
                    game_surface.blit(shield_text, (15, status_y))
                    status_y += 25
                
                if game_state['score_multiplier'] > 1:
                    multi_text = small_font.render(f"x{game_state['score_multiplier']} SCORE", True, (255, 105, 180))
                    game_surface.blit(multi_text, (15, status_y))
                    status_y += 25
                
                if game_state['slow_active']:
                    slow_text = small_font.render("SLOW MO", True, (50, 205, 50))
                    game_surface.blit(slow_text, (15, status_y))
                
                # 控制提示
                if game_state['score'] < 5:  # 前几分显示提示
                    help_font = pygame.font.SysFont(None, 20)
                    help_texts = [
                        "Arrow Keys to move, Shift to boost",
                        "Collect power-ups for special abilities",
                        "Avoid obstacles and oil spills",
                        "ESC to return to menu"
                    ]
                    for i, text in enumerate(help_texts):
                        help_text = help_font.render(text, True, (255, 255, 255))
                        game_surface.blit(help_text, (VIRTUAL_WIDTH//2 - help_text.get_width()//2, 
                                                     VIRTUAL_HEIGHT - 80 + i*15))
                
                # 更新窗口尺寸，确保游戏内容同步缩放
                WIDTH, HEIGHT = screen.get_size()  # 实时获取当前窗口尺寸
                scale_factor = min(WIDTH / VIRTUAL_WIDTH, HEIGHT / VIRTUAL_HEIGHT)
                scaled_width = int(VIRTUAL_WIDTH * scale_factor)
                scaled_height = int(VIRTUAL_HEIGHT * scale_factor)
                scaled_surface = pygame.transform.smoothscale(game_surface, (scaled_width, scaled_height))
                offset_x = (WIDTH - scaled_width) // 2
                offset_y = (HEIGHT - scaled_height) // 2
                screen.fill((0, 0, 0))
                screen.blit(scaled_surface, (offset_x, offset_y))
                pygame.display.flip()
    pygame.quit()
    sys.exit()
    
def test_audio_system():
    """测试音效系统"""
    print("=== 音效系统测试 ===")
    
    # 初始化pygame音频
    pygame.init()
    pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
    
    print("1. 创建音效...")
    create_sound_effects()
    
    print("2. 音效系统信息:")
    print(f"   - 引擎声: engine")
    print(f"   - 碰撞声: crash") 
    print(f"   - 得分声: score")
    print(f"   - 道具声: powerup")
    print(f"   - 音效音量: {SOUND_VOLUME}")
    print(f"   - 音乐音量: {MUSIC_VOLUME}")
    
    print("3. 测试音效播放...")
    test_sounds()
    
    print("4. 音效系统测试完成！")
    pygame.quit()

def test_sounds():
    """测试音效播放"""
    import time
    
    sounds_to_test = ['engine', 'score', 'powerup', 'crash']
    
    for sound_name in sounds_to_test:
        print(f"   测试 {sound_name} 音效...")
        try:
            play_sound(sound_name)
            time.sleep(0.3)  # 等待播放
            print(f"   ✓ {sound_name} 播放成功")
        except Exception as e:
            print(f"   ✗ {sound_name} 播放失败: {e}")
    
    print("   音效测试完成！")

if __name__ == "__main__":
    # 检查命令行参数
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == '--test-audio':
        test_audio_system()
    else:
        main()