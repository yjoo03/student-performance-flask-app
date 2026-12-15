# 학생 성적 데이터 웹사이트 (Flask)

[English](README.md) | **한국어**

학생 1,000명의 시험 점수 데이터를 공유하는 작은 Flask 웹사이트입니다. 실시간 차트, JSON API, 홈페이지 A/B 테스트, 이메일 구독 기능이 있습니다.

Python, Flask, pandas, Matplotlib으로 만들었습니다.

## 기능

- **요청할 때 그리는 차트:** 수학 점수 히스토그램(`?bins=`로 구간 수 지정)과 부모 학력별 평균 읽기 점수를 SVG로 돌려줍니다.
- **데이터 페이지:** `/browse.html`에서 전체 표, `/browse.json`에서 JSON.
- **요청 제한:** `/browse.json`은 IP당 1분에 한 번만 허용하고, 그 외에는 `Retry-After` 헤더와 함께 `429 Too Many Requests`로 답합니다. `/visitors.json`은 사용한 IP 목록입니다.
- **A/B 테스트:** 처음 방문자 10명에게는 제목 색이 다른 두 홈페이지를 번갈아 보여주고, 그 뒤로는 후원 페이지 클릭이 더 많았던 쪽을 보여줍니다.
- **이메일 구독:** `/email`로 POST하면 정규식으로 주소 형식을 확인하고, 올바른 주소만 저장합니다.

![수학 점수 히스토그램](images/dashboard1.svg)
![부모 학력별 읽기 점수](images/dashboard2.svg)

## 실행

```bash
pip install -r requirements.txt
python main.py
```

브라우저에서 `http://127.0.0.1:5001`을 여세요.

## 데이터

Kaggle의 학생 시험 점수 데이터(성별, 부모 학력, 급식 유형, 시험 준비 과정, 수학·읽기·쓰기 점수): https://www.kaggle.com/datasets/sadiajavedd/students-academic-performance-dataset
