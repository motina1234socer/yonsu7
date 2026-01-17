

label recording_room_result:
    if  roll_result == 2:
        "종이 더미 사이에서 열쇠 하나를 발견했다."
        $ inventory.append("녹음실 열쇠")
    elif roll_result == 1:
        "이번에는 아무것도 찾지 못했다."
    else:
        python:
            import random
            random = random.randint(1, 3)
        if random == 1:
            "허트만은 종이 더미를 뒤지던 중 바퀴벌레 한 마리를 발견했다."
            $ status["calm"] -= 7
        if random == 2:
            "허트만은 종이 더미를 뒤지던 중 흩날리던 먼지가 눈에 들어갔다."
            $ status["calm"] -= 2
        if random == 3:
            "쥐가 튀어나와 허트만에게 달려들었다."
            $ status["calm"] -= 5
    
    jump expression now_room