# 이 파일에 게임 스크립트를 입력합니다.

init:
    define now_room = ""

init python:
    textbox = 0


# image 문을 사용해 이미지를 정의합니다.
# image eileen happy = "eileen_happy.png"
image aud = "에드.png"

image ali normal = "char/앨리스-평소.png"
image ali angry = "char/앨리스-짜증.png"
image ali smile = "char/앨리스-웃음.png"
image ali sad = "char/앨리스-걱정.png"

# 배경 이미지
image office = "bg/that_couch.jpg"
image memory_room = "bg/memory room.png"
image recording_room = "bg/recording room.png"
# 게임에서 사용할 캐릭터를 정의합니다.
define hur = Character('허트만', color="#205cac")
define aud = Character('오드리', color="#189941")
define ali = Character('앨리스', color="#c0488b")

# 여기에서부터 게임이 시작합니다.
label start:

    menu:
        "프롤로그 스킵":
            jump chapter1
        "프롤로그 진행":
            pass
    
    "...{w}...{w}..."

    # 허트만 소개 톤 완화 및 직무 설명 추가
    hur "내가 보안국에서 일한지 벌써 10년이다.{w} 이젠 더 이상 놀랄 일도, 기대할 일도 남아있지 않은 것 같다."
    
    hur "내 일은 처형 전 사형수의 기억을 추출해 뉴스로 공개하는 것이다.{w} \n매일 끔찍한 기억을 접하다 보니 마음이 텅 빈 것 같았다."
    
    hur "조금 쉬어보려고 형사과에서 범죄기록실로 옮겨갔는데 {w=0.1}\n어딜 가든 꿀이란 건 없다는 걸 깨달았다."
    
    hur "매번 토나오는 기록들을 내가 관리하고 보고해야 하니 죽을맛이었다."
    
    hur "차라리 죽는 게 좋았을지도 모른다. {w}진정한 고통을 겪지 않을 수 있었을 테니..."


label prologue:
    
    pause 1.0
    
    scene office with dissolve

    show aud at center with dissolve

    aud "실장님 여기 서류 확인 좀 해주실 수 있나요?"    

    hur "또 뭐야, 오드리. 나 지금 바빠."

    aud "정말 중요한 사안이라서요. 내일 집행될 사형수입니다. 시간 좀 내주세요."

    hur "에휴 알았다... 뭐가 그리 중요하다고."

    python:
        textbox = 1
    "서류" "{color=#000}이름 : 샘 H. 오넬\n나이: 23세\n직업: 소규모 IT 기업 PCH 대표\n범죄기록: 1급 살인(마취가스 사용), 정보통신망법 위반, 사기 등 다수"


    python:
        textbox = 0
    "허트만은 보고서를 넘겨받아 대충 훑어보았다."

    python:
        textbox = 0
    hur "이 녀석  젊은데 범죄 기록이 이 모양이야?"

    aud "이 인간 대인공포증이랑 강박증이 심해서 비명 질러대고 일기에다 죽고 싶다 이딴 거 쓰곤 했답니다.{w}\n근데 자기 엄마 죽고선 완전히 미쳐버렸대요."
    
    aud "자가복제 바이러스? 그런 거를 만들어갖고 개인정보 모아서 사람 여럿 죽여갖고 내일이 사형 집행일입니다."

    aud "이 사람 잡는데 브라이언이란 사람이 큰 공을 세웠다는 모양이에요. {w}표창장 받았답니다."

    aud "내일 아침에 일 치룰 건데 {w}장비 점검은 제가 할테니까는 허트만 씨는 기억 분석에 집중해주세요."
    
    hur "그래 알았다. {w}자네는 슬슬 퇴근해. 집사람이 힘들겠어."

    aud "옙 좋은 밤 되세요."

    hide aud with dissolve
    
    python:
        textbox = 0
    "허트만은 곁눈질로 서류를 다시 한 번 훑어보았다."

    hur "(참 나, 이 젊은 놈이 병원 한 번 갈 용기가 없어서 이 지경이 됐겠지.)"

    hur "(이 녀석 머리통에서 뭐가 나올지 궁금하군.)"

    hide aud with dissolve
    
    python:
        textbox = 0

    scene black with dissolve    
    pause 1.0

    play music "audio/sound/machine.mp3" fadein 0.3

    scene memory_room with dissolve

    pause 1.0

    

    aud "실장님, 기억 추출 준비가 다 됐습니다."

    aud "장비 점검도 완료했고요. 이제 시작할까요?"

    hur "그려, 시작해."

    scene black with dissolve

    python:
        textbox = 0

    "허트만은 철제 레버의 손잡이를 잡고 천천히 당겼다."

    pause 1.0

    play sound "audio/sound/지잉지잉.mp3"
    stop music fadeout 0.5
    pause 2.0

label chapter1:
    $ now_room = "recording_room"

    scene recording_room with dissolve

    "허트만은 정신을 차리고 주변을 둘러보았다"

    python:
        textbox = 0

    hur "여긴... 어디야?"
    hur "저기요? 거기 누구 없어요?"
    python:
        textbox = 0
    "허트만은 방 안을 살펴보기 시작했다."


label recording_room:
    call screen find


        
label after_find:
    python:
        textbox = 0
    $ have_to_go = now_room + "_result"    
    jump expression have_to_go