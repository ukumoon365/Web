# CSS
## 스타일, 스타일 시트
```
기본형
    선택자 { 속성1: 속성값1; 속성2: 속성값2;}
ex) 
    p text-align: center; 
        color: blue;
        
    p text-align: center; color: blue;
```    
## 주석: /*

## 스타일 시트
``` 
    - 브라우저 기본 스타일: 웹브라우저에서 기본 제공
    
    - 사용자 스타일: 사이트 제작자가 제작
        ○ 인라인 스타일
    <body>
        <p style="color: blue;">레드향</p>
    </body>
        
        ○ 내부 스타일 시트
        <style>
             h1 {
                 padding: 10px;
                 background-color: #222;
                 color: #fff;
            }
        </style>
        ○ 외부 스타일 시트
        test.css
        h2 {
            padding: 10px;
            background-color: #222;
            color: red;
        }
        
        main.html
        <link rel="stylesheet" href="./test.css">
        <body>
            <h2>레드향</h2>
        </body>
```        
## 기본 선택자
```
    - 전체 선택자
    기본형
        *{속성: 값; ....}

    - 마진, 패딩: 문서 내용과 브라우저 테두리 사이 약간의 여백
    ex)
    <style> * { margin: 0;} </style>
    
    - 타입 선택자
    기본형
        태그 { 스타일 규칙}
    ex)
    <style>
    p {font-style: italic; /* 이탤릭체 */}
    </style>
```
## 클래스 선택자
```
기본형
    .클래스명 {스타일 규칙}
<style>
.accent {
    border: 1px solid #000;
    padding: 5px;}
</style>

<h3 class = "accent">레드향</h3>

```
## id 선택자
```
기본형
    #아이디명 {스타일 규칙}
    #container {
        width: 500px;
        margin: 10px auto;
        padding: 10px;
        border: 1px solid #000;
    }
```

## 그룹 선택자
```
기본형
    선택자1, 선택자2 {스타일 규칙}
    h4, h5 {text-align: center;}
    
    <h4>레드향</h4>
    <h5>레드향</h5>
```

## 캐스케이딩
```
스타일 시트에서 우선순위가 위에서 아래로 적용 (계단식)
    - 스타일 우선순위: 규칙 중요도, 적용 범위에 따라 우선 순위가 결정 / 위에서 아래로 스타일 적용
    
    - 스타일 상속: 태그의 포함 관계에 따라 부모 -> 자식 / 위 -> 아래
    
스타일 우선순위
    사용자 스타일
        ⬇️
    제작자 스타일
        ⬇️
    브라우저 기본 스타일
    
중요도가 같다면 적용 범위에 따라 우선순위 적용
    !important: 어떤 스타일보다 우선 적용
        ⬇️
    인라인 스타일: 태그 안에 style 속성을 사용 / 해당 태그만 적용
        ⬇️
    id 스타일: 한 문서에 한번만 사용 가능 (#)
        ⬇️
    클래스 스타일: 한 문서에서 여러번 적용 가능 (.)
        ⬇️
    타입 스타일: 특정 태그에 스타일을 똑같이 적용
```  

## 스타일 상속 
자식 요소에서 별도로 스타일을 지정하지 않으면 부모 요소의 스타일 속성이 전달