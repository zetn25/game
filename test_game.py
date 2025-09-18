#!/usr/bin/env python3
"""
简化的游戏测试版本 - 用于快速验证音效和游戏功能
"""

import pygame
import sys
import random
import math

# 基本设置
WIDTH, HEIGHT = 400, 600
FPS = 60

# 音效设置
SOUND_VOLUME = 0.5
sound_effects = {}

def create_test_sounds():
    """创建测试音效"""
    global sound_effects
    
    try:
        import tempfile
        import wave
        import struct
        
        def create_beep(frequency, duration):
            sample_rate = 22050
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
        
        sound_effects['move'] = create_beep(200, 0.1)
        sound_effects['score'] = create_beep(500, 0.3)
        sound_effects['crash'] = create_beep(100, 0.5)
        
        print("测试音效创建成功！")
        
    except Exception as e:
        print(f"音效创建失败: {e}")
        sound_effects = {'move': None, 'score': None, 'crash': None}

def play_sound(name, volume=None):
    """播放音效"""
    if name in sound_effects and sound_effects[name]:
        try:
            vol = volume if volume is not None else SOUND_VOLUME
            sound_effects[name].set_volume(vol)
            sound_effects[name].play()
        except Exception as e:
            print(f"音效播放失败: {e}")

def main():
    """主测试函数"""
    print("=== 游戏音效测试 ===")
    
    pygame.init()
    pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=512)
    
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("音效测试游戏")
    
    # 创建音效
    create_test_sounds()
    
    # 游戏对象
    player_pos = [WIDTH // 2, HEIGHT - 100]
    score = 0
    font = pygame.font.Font(None, 36)
    
    clock = pygame.time.Clock()
    running = True
    
    print("控制说明:")
    print("- 方向键左右移动 (播放移动音效)")
    print("- 空格键得分 (播放得分音效)")
    print("- C键碰撞 (播放碰撞音效)")
    print("- ESC退出游戏")
    
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_SPACE:
                    score += 1
                    play_sound('score')
                    print(f"得分! 当前分数: {score}")
                elif event.key == pygame.K_c:
                    play_sound('crash')
                    print("碰撞音效!")
        
        # 移动控制
        keys = pygame.key.get_pressed()
        moved = False
        if keys[pygame.K_LEFT] and player_pos[0] > 0:
            player_pos[0] -= 5
            moved = True
        if keys[pygame.K_RIGHT] and player_pos[0] < WIDTH - 40:
            player_pos[0] += 5
            moved = True
        
        if moved:
            play_sound('move', 0.3)
        
        # 绘制
        screen.fill((30, 30, 60))
        
        # 绘制玩家
        pygame.draw.rect(screen, (255, 0, 0), (player_pos[0], player_pos[1], 40, 60))
        
        # 绘制分数
        score_text = font.render(f"Score: {score}", True, (255, 255, 255))
        screen.blit(score_text, (10, 10))
        
        # 绘制说明
        small_font = pygame.font.Font(None, 24)
        instructions = [
            "左右方向键: 移动",
            "空格键: 得分",
            "C键: 碰撞音效",
            "ESC: 退出"
        ]
        
        for i, instruction in enumerate(instructions):
            text = small_font.render(instruction, True, (200, 200, 200))
            screen.blit(text, (10, HEIGHT - 100 + i * 25))
        
        pygame.display.flip()
        clock.tick(FPS)
    
    print(f"游戏结束! 最终分数: {score}")
    pygame.quit()

if __name__ == "__main__":
    main()