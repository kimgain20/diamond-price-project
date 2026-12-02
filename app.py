from pathlib import Path

import joblib
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "diamond_model.joblib"
CSV_PATH = BASE_DIR / "diamonds.csv"

model = joblib.load(MODEL_PATH)
diamonds = pd.read_csv(CSV_PATH)


def choose_grade(column_name):
    choices = sorted(diamonds[column_name].dropna().unique().tolist())

    while True:
        print(f"\n{column_name} 선택지:")
        for index, choice in enumerate(choices, start=1):
            print(f"{index}. {choice}")

        selected = input(f"{column_name} 번호를 입력하세요: ").strip()
        if selected.isdigit():
            choice_index = int(selected)
            if 1 <= choice_index <= len(choices):
                return choices[choice_index - 1]

        print("잘못된 입력입니다. 선택지에 있는 번호를 다시 입력하세요.")


def get_carat():
    while True:
        try:
            carat = float(input("캐럿을 입력하세요 (0.20~5.01): ").strip())
            if 0.20 <= carat <= 5.01:
                return carat
        except ValueError:
            pass

        print("잘못된 입력입니다. 0.20에서 5.01 사이의 숫자를 다시 입력하세요.")


def predict_price():
    carat = get_carat()
    cut = choose_grade("cut")
    color = choose_grade("color")
    clarity = choose_grade("clarity")

    input_row = pd.DataFrame(
        [[carat, cut, color, clarity]],
        columns=["carat", "cut", "color", "clarity"],
    )
    predicted_price = float(model.predict(input_row)[0])
    print(f"예측 가격: ${predicted_price:,.2f}")


def main():
    while True:
        print("\n1. 가격 예측")
        print("0. 종료")
        menu = input("선택하세요: ").strip()

        if menu == "1":
            predict_price()
        elif menu == "0":
            print("프로그램을 종료합니다.")
            break
        else:
            print("잘못된 입력입니다. 1 또는 0을 입력하세요.")


if __name__ == "__main__":
    main()
