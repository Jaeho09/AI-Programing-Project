def calculate_pace():
    """
    주행 거리와 걸린 시간을 입력받아
    러닝 페이스(1km당 소요 시간)와 평균 속도(km/h)를 계산합니다.
    """
    print("\n🏃‍♂️ 러닝 페이스 계산기 🏃‍♂️\n")
    try:
        # 달린 거리 입력
        distance_km = float(input("달린 거리를 입력하세요 (km 단위. 예: 5.5): "))
        
        # 소요 시간 입력
        print("걸린 시간을 입력하세요:")
        hours = int(input("- 시(Hours): "))
        minutes = int(input("- 분(Minutes): "))
        seconds = int(input("- 초(Seconds): "))

        # 총 걸린 시간을 초(second) 단위로 변환
        total_seconds = (hours * 3600) + (minutes * 60) + seconds
        
        if total_seconds <= 0 or distance_km <= 0:
            print("\n❌ 거리는 0 초과, 시간은 1초 이상이어야 합니다.")
            return

        # 1. 평균 페이스 계산 (1km 뛰는 데 걸린 시간)
        seconds_per_km = total_seconds / distance_km
        pace_minutes = int(seconds_per_km // 60)
        pace_seconds = int(seconds_per_km % 60)
        
        # 2. 평균 속력 계산 (1시간에 뛸 수 있는 거리, km/h)
        total_hours = total_seconds / 3600.0
        speed_kmh = distance_km / total_hours

        # 결과 출력
        print("\n" + "="*30)
        print("          분석 결과          ")
        print("="*30)
        print(f"📍 총 주행 거리: {distance_km:.2f} km")
        print(f"⏱️ 총 소요 시간: {hours}시간 {minutes}분 {seconds}초")
        print("-" * 30)
        print(f"👟 평균 페이스: {pace_minutes}'{pace_seconds:02d}\" /km")
        print(f"💨 평균 속도:   {speed_kmh:.2f} km/h")
        print("="*30 + "\n")

    except ValueError:
        print("\n❌ 잘못된 입력입니다. 숫자만 정확하게 입력해 주세요!")

if __name__ == "__main__":
    calculate_pace()
