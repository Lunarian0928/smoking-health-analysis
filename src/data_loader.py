# src/data_loader.py
import pandas as pd

def load_csv(filepath, encoding="utf-8"):
    """
    CSV 파일을 읽어 DataFrame으로 반환합니다.
    filepath: str - 파일 경로
    encoding: str - 인코딩 (기본값: utf-8)
    """
    try:
        with open(filepath, "r", encoding=encoding) as f:
            return pd.read_csv(f)
    except FileNotFoundError:
        print(f"{filepath} 파일을 찾을 수 없습니다.")
    except UnicodeDecodeError:
        print(f"{encoding} 인코딩으로 파일을 열 수 없습니다.")
    except Exception as e:
        print(f"파일을 여는 중 오류가 발생했습니다: {e}")
    return None