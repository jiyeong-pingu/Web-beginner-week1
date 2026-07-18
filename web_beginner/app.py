# 라이브러리 가져오기: 파이썬한테 flask 폴더에 가서 쓸 도구들 꺼내오라고 하는 것
from flask import Flask, render_template, request

# 웹 서버 만들기: app이라는 변수에 Flask 서버 본체를 담음
# __name__은 현재 파일 위치를 기준으로 static이랑 templates 폴더를 찾으라는 기준점임
app = Flask(__name__)

# GET 요청을 받는 라우트
# @는 데코레이터, 바로 밑 함수를 Flask 전용 기능으로 업그레이드해줌
# '/'은 메인 주소 (네이버 칠 때 naver.com만 치고 들어오는 빈 주소 상태)
# methods=['GET']은 사용자가 정보 가져오려고(GET) 주소 입력해 들어왔을 때만 함수 실행하도록 하는 제한임
@app.route('/', methods=['GET'])
def index():
    # templates/index.html 파일을 render_template이 읽어서 브라우저 화면에 띄워줌
    return render_template('index.html')

# POST 요청을 받는 라우트
# '/submit'은 주소창 뒤에 /submit이 붙는 경로를 뜻함
# methods=['POST']는 사용자가 폼에 데이터 채워서 POST 버튼 눌렀을 때만 작동하라는 제한임
@app.route('/submit', methods=['POST'])
def submit():
    # 사용자가 HTML 입력창(name="username")에 쓴 이름을 request로 뽑아서 파이썬 변수에 저장함
    # 뒤에 'Guest'는 혹시 이름 입력 안 하고 보냈을 때 오류나지 말라고 넣어둔 기본값임
    user_name = request.form.get('username', 'Guest')
    
    # f-string 문법으로 HTML 코드 사이에 사용자가 보낸 이름 변수를 끼워 넣어서 브라우저에 영수증처럼 돌려줌
    return f"<h1>{user_name}님, Flask 서버가 POST 요청을 성공적으로 처리했습니다.</h1><a href='/'>돌아가기</a>"

# 서버 실행부: 내가 터미널에서 'python app.py'라고 직접 실행했을 때만 아래 코드를 켜라는 안전장치
if __name__ == '__main__':
    # 웹 서버 가동하기, debug=True를 켜두면 코드 수정하고 저장(Ctrl+S)할 때마다 서버가 알아서 새로고침됨
    app.run(debug=True)