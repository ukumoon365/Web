# HTML
## HTML: 웹 문서를 만드는 언어
```
    <!DOCTYPE html> : 웹 문서 유형을 지정
    <html lang="ko"> : <html>문서의 시작 / </html>문서의 끝
                            lang으로 언어 지정
        <head>: 웹문서의 정보
                - <meta>: 화면 글자를 어떤 인코딩을 사용할 지 지정 / 
                        웹사이트의 키워드나 간단한 설명, 제작장 정보 등 정보 저장 가능
                - <title>: 웹 문서의 제목
            <title>웹 문서 만들기</title>
        </head> 
        <body> : 실제 웹 브라우저에 표시할 내용
            <h1>웹 개발 기초</h1>
            <p>HTML</p>
            <p>CSS</p>
            <p>javascript</p>
        </body>
    </html>
```
## 시맨틱 태그 (semantic tag)
```
    의미와 역할을 부여하는 태그
                    - 웹 문서 구조를 만듬
                        ◊ <header>: 헤더 영역
                        ◊ <nav>: 같은 웹 문서 아네서 다른 위치로 연결하거나 다른 웹 문서로 연결하는 링크
                            웹문서의 위치에 영향을 받지 않음 -> 헤어, 푸터, 사이드 바 안에 포함 가능 / 독립 사용 가능
                            여러개의 <nav>를 사용할 경우 id 속성을 지정하여 서로 다른 스타일 적용 가능
                        ◊ <main>: 메인 콘텐츠 ⭐ 웹 문서에서 한 번만 사용 가능
                        ◊ <article>: 실제 보여주고 싶은 내용
                                여러개 사용 가능 / 중첩 사용 가능
                        ◊ <section>: 2개 이상의 콘텐츠를 묶는 용도
                        ◊ <aside>: 사이드바 영역
                        ◊ <footer>: 맨 아래에 푸터 영역 생성
                                푸터에는 사이트정보, 저작권, 연락처등 기재
                                <header>, <section>, <article>등 다른 시맨틱 태그 혼용 가능
                        ◊ <div>: 영역을 구별, 스타일로 문서 꾸미기
                            id, class 속성을 사용하여 구조를 만들거나 스타일 적용
```
## 텍스트 태그
```
    - <hn>: 제목을 나타내는 태그
        ○ 1~6의 숫자가 들어가고 클 수록 큰 제목
    ex) <h1> 큰 제목 </h1> 

    - <p>: 텍스트 단락 생성
    - <br>: 줄 바꿈 태그

    - <blockquote>: 인용문 사용

    - <strong> / <b>: 텍스트를 굵게 표시
                strong: 경고, 주의사항 같은 내용
                b: 단순 굵게 표시하려는 의도
    - <em> / <i>: 텍스트에 기울기 효과 
                em: 강조의 의도
                i: 마음속의 생각이나 용어, 관용구 사용
    - 그 외 (다양한 태그가 존재함)
    <hr>	수평 구분선
    <u>	밑줄 표시
    <mark>	형광펜 효과
    <small>	작은 글씨 표시
    <s>	더 이상 유효하지 않은 내용 표시
    <ins>	새롭게 삽입된 내용 표시
    <del>	삭제된 내용 표시
    <abbr>	약어 또는 축약어 표시
    <cite>	작품의 제목 표시
    <q>	짧은 인용문 표시
    <code>	프로그램 코드 표시
    <sub>	아래 첨자
    <sup>	위 첨자
    <span>	인라인 영역 구분
```
## 목록 태그
```
순서가 있는 목록 태그
    - <ol> / <li>
    <ol>: 순서가 있는 목록 / start 속성을 이용하여 시작 번호 변경 가능
    <il>: 목록의 내용을 서술

순서가 없는 목록 태그
    - <ul> / <li>
    <ul>: 항목 앞에 작은 원이나 사각형을 붙여 구분
    
설명 목록을 만드는 태그
    - <dl>, <dt>, <dd>
    <dl>
        <dt>이름</dt>
    <dd>값</dd>
    </dl>
```

## 표 만들기
```
<table>
    - <tr> : 행
    - <td>: 열
</table>
    
    - <th>: 제목 행

표 구성
    - <thead>: 제목
    - <tbody>:본문
    - <tfoot>: 요약

행, 열 합치기
    - rowspan="합칠 행의 셀의 개수"
    - clospan="합칠 열의 셀의 개수"
    
열 묶기
<colgroup>
    <col>
</colgroup>
⚠️ <colgroup>, <col>은 <caption>태그 다음에 써야함

<col>에는 span, 스타일 지정가능
<col style="background-color: #99CCFF;">
```


## 멀티미디어 삽입
```
    - <img src="경로" alt="대체용 텍스트">

사진 크기
    - %: 현재 브라우저의 창 너비와 높이 기준으로 크기를 결정
    - px: 해당 픽셀 크기로 고정

오디오와 비디오 삽입
    - <object width="" height="" data="파일"></object>: 외부 리소스를 HTML 문서 안에 삽입
    data 속성에 멀티미디어 파일을 지정
    ✅ PDF파일을 삽입하면 PDF리더기가 자동 포함

    - <embed src="경로" width="" height="">:외부 콘텐츠를 웹페이지에 삽입
    Object, audio, video 태그를 지원하지 않는 웹브라우저를 고려하여 <embed>사용

✅ 웹 브라우저에서 지원하는 멀티미디어 파일
-	확장자	설명
비디오	mp4	무료(웹), 라이선스 ⭕️
    webm	무료, 화질 우수
오디오	mp3	무료, 대부분의 파일
    mp4, m4a	AAC코덱을 사용 -> mp3의 문제점 개선

    mp3	mp4	webm

익스플로러	⭕️	⭕️	❌

크롬	    ⭕️	⭕️	⭕️

파이어폭스	⭕️	⭕️	⭕️

사파리	⭕️	⭕️	❌

오페라	⭕️	⭕️	⭕️

ios 사파리	⭕️	⭕️	❌

안드로이드 브라우저 ⭕️	⭕️	❌

<audio>, <video>
✅ HTML5부터 재생 플러그인 없이 웹브라우저 안에서 바로 재생 가능
    
    - <audio src="경로"></audio>
    - <video src="경로"></video>
    
    - 속성
    controls: 플레이어 화면에 컨트롤 바 표시
    autoplay: 자동 실행
    loop: 반복 재생
    muted: 소리 제거
    preload: 파일의 로딩 방법 지정 | auto, metadata, none | 기본값 auto
    width, height: 크기 지정
    poster="파일 이름": <video>속성으로 재생하기 전 표시 할 포스터 이미지

    ✅ autoplay loop 설정으로 audio는 배경 음악 / video는 자동 재생
```

## 하이퍼 링크
```
    - <a>, href 속성
    <a href="링크 주소"> 텍스트, 이미지 </a>

    - target 속성: 링크를 새 탭으로 열기
    target="_blank" 
```
