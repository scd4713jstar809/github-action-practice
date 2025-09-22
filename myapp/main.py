from flask import Flask

# Flask 애플리케이션 객체 생성
app = Flask(__name__)

@app.route("/")
def hello():
    return "Hello, GitHub Actions + Docker + Flask!"


# gunicorn으로 실행할 경우에는 아래 if 블록은 필요 없음
# 하지만 로컬에서 python main.py 로 테스트할 때 유용
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8001, debug=True)

