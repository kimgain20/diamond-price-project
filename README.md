# 다이아몬드 가격 예측 프로젝트

이 프로젝트는 다이아몬드의 캐럿, 컷, 색상, 투명도를 이용해 가격을 예측합니다.

## CSV 파일 준비

다음 링크에서 `diamonds.csv`를 내려받으세요.

https://github.com/mwaskom/seaborn-data/blob/master/diamonds.csv

다운로드한 CSV 파일을 이 프로젝트 폴더에 `diamonds.csv`라는 이름으로 넣습니다.

## 설치 및 실행

아래 명령을 순서대로 실행합니다.

```bash
python -m pip install -r requirements.txt
python train.py --finalize
python app.py
```

`python train.py --finalize`는 모델을 학습하고 `diamond_model.joblib` 파일로 저장합니다.
`python app.py`는 터미널 기반 가격 예측 메뉴를 실행합니다.
