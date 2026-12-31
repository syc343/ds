나이 = input("나이를 입력하세요: ").strip()

if not 나이.isdecimal():
    print(f"나이를 입력하세요{나이!r}")
elif int(나이) > 120:
    print("나이는 120세 이하로 적어주세요.")

else:
    시각 = input("시각를 입력하세요: ").strip()

    if not 시각.isdecimal():
        print(f"시각를 입력하세요{시각!r}")
    elif int(시각) > 23:
        print("영화는 23시 까지 입니다.")
    else:
        나이 = int(나이)
        시각 = int(시각)

        if 나이 <= 6:
            구분 = "영유아"
            기본 = 0
        elif 나이 <= 12:
            구분 = "어린이"
            기본 = 7000
        elif 나이 <= 18:
            구분 = "청소년"
            기본 = 9000
        elif 나이 <= 64:
            구분 = "일반"
            기본 = 12000
        else:
            구분 = "경로"
            기본 = 6000
       
        if 시각 <= 9:
            할인 = 기본 * 20 // 100 
        else:
            할인 = 0
        결제 = 기본 - 할인
        print("="*30)
        print("     한빛시네마 입장권")
        print("-"*30)
        print(f"관람객    : {구분} ({나이}세)")
        print(f"상영 시각 : {시각:02d}시")
        print(f"기본 요금 : {기본:,}원")
        print(f"조조 할인 : -{할인:,}원" if 할인 else "조조 할인 : 해당 없음")
        print("-"*30)
        print(f"결제 금액 : {결제:,}원")
        print("="*30)

