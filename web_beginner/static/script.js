// 브라우저가 HTML 문서의 모든 태그를 다 읽고 조립할 때까지 기다리는 안전장치
// HTML이 다 로드되기도 전에 자바스크립트가 버튼을 찾으려고 하는 에러 방지
document.addEventListener('DOMContentLoaded', function() {
    
    // HTML 파일 안에서 id가 'alertBtn'인 버튼 태그를 alertBtn이라는 변수에 저장함
    const alertBtn = document.getElementById('alertBtn');

    // 변수에 저장한 버튼에게 '감시자(Event Listener)'를 붙여줌
    // 사용자가 이 버튼을 click하면, 바로 뒤에 있는 함수({})를 실행하라는 뜻
    alertBtn.addEventListener('click', function() {
        
        // 브라우저 상단에 흰색 알림창을 띄워주는 자바스크립트 기본 명령어
        alert('반갑습니다! script.js가 성공적으로 작동합니다.');
        
    }); // 이벤트 리스너 끝
    
}); // DOMContentLoaded 끝