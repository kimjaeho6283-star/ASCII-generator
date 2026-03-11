import numpy as np
from PIL import Image, ImageEnhance

def process_ascii_art(image_path, settings):
    # 1. 이미지 로드
    img = Image.open(image_path)
    
    # 2. Brightness (이미지 기준 0.00)
    # 1.0이 원본이므로 1.0 + settings['brightness']로 계산
    enhancer_b = ImageEnhance.Brightness(img)
    img = enhancer_b.enhance(1.0 + settings['brightness'])
    
    # 3. Contrast (이미지 기준 1.00)
    enhancer_c = ImageEnhance.Contrast(img)
    img = enhancer_c.enhance(settings['contrast'])
    
    # 4. 해상도 및 캐릭터 스케일 적용 (Resolution & Character Scale)
    # Resolution이 높을수록(숫자가 커질수록) 출력되는 문자의 수는 적어집니다.
    w, h = img.size
    new_w = int(w / settings['resolution'])
    new_h = int((h / settings['resolution']) * settings['char_scale'])
    img = img.resize((new_w, new_h)).convert("L") # 흑백(L) 모드 변환
    
    # 5. 사용자 지정 캐릭터 셋 (Characters / Emojis)
    # 이미지에 있던 문자열: . : - = + * # % @
    char_list = list(settings['char_set'])
    num_chars = len(char_list)
    
    # 6. 픽셀을 문자로 매핑
    pixels = np.array(img)
    ascii_rows = []
    for row in pixels:
        # 각 픽셀 밝기(0~255)를 문자 리스트의 인덱스로 변환
        line = "".join([char_list[pixel * (num_chars - 1) // 255] for pixel in row])
        ascii_rows.append(line)
        
    return "\n".join(ascii_rows)

# --- 사용자가 설정한 값 적용 ---
my_settings = {
    'brightness': 0.00,
    'contrast': 1.00,
    'char_set': ".:-=+*#%@",  # 이미지의 Characters 칸에 있던 문자들
    'resolution': 6,          # ASCII Resolution: 6
    'char_scale': 0.90        # Character Scale: 0.90
}

# 실행
# result = process_ascii_art("your_image.jpg", my_settings)
# print(result)