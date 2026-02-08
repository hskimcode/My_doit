import speech_recognition as sr

def wav_to_text(audio_file, output_file):
    # 1. 인식기 객체 생성
    recognizer = sr.Recognizer()

    try:
        # 2. 오디오 파일 열기
        with sr.AudioFile(audio_file) as source:
            print(f"'{audio_file}' 파일을 읽고 있습니다...")
            # 파일 전체를 읽어오기
            audio_data = recognizer.record(source)

        # 3. 구글 STT를 통해 텍스트로 변환 (한국어)
        print("텍스트로 변환 중입니다. 잠시만 기다려 주세요...")
        text = recognizer.recognize_google(audio_data, language='ko-KR')

        # 4. 화면 출력 및 텍스트 파일 저장
        print("-" * 30)
        print("인식된 내용:")
        print(text)
        print("-" * 30)

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(text)
            print(f"성공적으로 '{output_file}'에 저장되었습니다.")

    except FileNotFoundError:
        print(f"오류: '{audio_file}' 파일을 찾을 수 없습니다. 파일 이름을 확인해 주세요.")
    except sr.UnknownValueError:
        print("오류: 음성을 인식할 수 없습니다. 파일에 소리가 너무 작거나 노이즈가 심할 수 있습니다.")
    except sr.RequestError as e:
        print(f"오류: 구글 서버 요청 실패; {e}")
    except Exception as e:
        print(f"예상치 못한 오류 발생: {e}")

if __name__ == "__main__":
    wav_to_text("kim.wav", "kim.txt")