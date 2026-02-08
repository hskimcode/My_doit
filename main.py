import sounddevice as sd
import numpy as np
import speech_recognition as sr
from scipy.io.wavfile import write
import io

def speech_to_text_15s_mode():
    # 설정
    fs = 44100            # 샘플링 레이트
    total_seconds = 15    # 총 녹음 시간 (15초)
    step_seconds = 5      # 화면 갱신 단위 (5초)
    filename = "output.txt"
    
    recognizer = sr.Recognizer()

    print(f"--- 음성 인식 프로그램 (15초 녹음 모드) ---")
    print("종료하려면 Ctrl+C를 누르세요.")

    try:
        # InputStream을 사용하여 직접 마이크 데이터를 읽음
        with sd.InputStream(samplerate=fs, channels=1, dtype='int16') as stream:
            while True:
                all_chunks = []
                
                # 15초를 5초씩 나누어 3번 반복 (15, 10, 5초 표시)
                for i in range(total_seconds, 0, -step_seconds):
                    # \r을 사용하여 한 줄에서 카운트다운 업데이트
                    print(f"\r[듣고 있습니다...] 남은 시간: {i:2d}초 ", end="", flush=True)
                    
                    # 5초 분량의 데이터를 읽음
                    chunk, overflowed = stream.read(int(step_seconds * fs))
                    all_chunks.append(chunk)
                
                print("\n[인식 중... 잠시만 기다려 주세요]")

                # 5초씩 모은 3개의 조각을 합쳐 15초 데이터를 만듦
                recording = np.concatenate(all_chunks, axis=0)
                
                # 메모리 내 WAV 파일 생성
                byte_io = io.BytesIO()
                write(byte_io, fs, recording)
                byte_io.seek(0)

                # 음성 인식 수행
                with sr.AudioFile(byte_io) as source:
                    audio_data = recognizer.record(source)
                    try:
                        # 한국어 설정으로 구글 STT 호출
                        text = recognizer.recognize_google(audio_data, language='ko-KR')
                        
                        # 화면 출력 및 파일 저장
                        print(f"-> 인식된 내용: {text}")
                        with open(filename, "a", encoding="utf-8") as f:
                            f.write(text + "\n")
                            
                    except sr.UnknownValueError:
                        print("..소리가 작거나 내용을 인식할 수 없습니다.")
                    except sr.RequestError as e:
                        print(f"!! 구글 서버 연결 에러: {e}")

    except KeyboardInterrupt:
        print("\n--- 프로그램을 종료합니다 ---")
    except Exception as e:
        print(f"\n!! 오류 발생: {e}")

if __name__ == "__main__":
    speech_to_text_15s_mode()