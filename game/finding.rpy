init:
    
    define inventory = []
    define roll_result = 0
    define status = {"obsv": 40, "logi": 30, "calm": 45, "intu": 45, "tech": 40}
    

screen find:
    frame:
        vbox:
            text "[roll_result]"

    frame:
        
        xalign .05
        yalign .95

        vbox:
            spacing 20

            text "Recording Room" size 40 color "#FFFFFF" xalign .5

            textbutton "탐색" action Show("dice_roll", status_name="obsv")
            textbutton "획득"
            textbutton "사용"
            textbutton "물품"
            textbutton "상태" action Show("status_window")
            textbutton "닫기" action Hide("find")

screen status_window():
    frame:
        xalign .05
        yalign .95
        vbox:

            
            
            text "Status" size 36 color "#F09020" xalign .5
            text "관찰: [status['obsv']]" size 24 color "#FFFFFF"
            text "논리: [status['logi']]" size 24 color "#FFFFFF"
            text "침착: [status['calm']]" size 24 color "#FFFFFF"
            text "직관: [status['intu']]" size 24 color "#FFFFFF"
            text "기술: [status['tech']]" size 24 color "#FFFFFF"

            textbutton "닫기" action Hide("status_window")
screen dice_roll(status_name):
    frame:
        yalign .5
        xalign .5
        vbox:
            spacing 15
            
            python:
                import random
                for i in range(4):
                    roll = random.randint(1, 100)
                if roll <= status[status_name] // 2:
                    result = "대성공"
                elif roll <= status[status_name]:
                    result = "성공"
                else:
                    result = "실패"
            text "판정: [status_name] - [status[status_name]]" size 24 color "#FFFFFF" xalign .5
            text "주사위 결과: [roll]" size 20 color "#FFFFFF" xalign .5
            text "판정 결과: [result]" size 20 color "#FFFFFF" xalign .5
            if result == "대성공":
                $ roll_result = 2
            elif result == "성공":
                $ roll_result = 1
            else:
                $ roll_result = 0
            textbutton "닫기" action (Hide("dice_roll"), Jump("after_find"))

        