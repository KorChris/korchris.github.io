# [카카오톡 블라인드 채용] 오픈채팅방

**Date:** 2024-12-03

# [카카오톡 블라인드 채용] 오픈채팅방

### 문제 설명

오픈채팅방
카카오톡 오픈채팅방에서는 친구가 아닌 사람들과 대화를 할 수 있는데, 본래 닉네임이 아닌 가상의 닉네임을 사용하여 채팅방에 들어갈 수 있다.

신입사원인 김크루는 카카오톡 오픈 채팅방을 개설한 사람을 위해, 다양한 사람들이 들어오고, 나가는 것을 지켜볼 수 있는 관리자창을 만들기로 했다. 

채팅방에 누군가 들어오면 다음 메시지가 출력된다.

"[닉네임]님이 들어왔습니다."

채팅방에서 누군가 나가면 다음 메시지가 출력된다.

"[닉네임]님이 나갔습니다."

채팅방에서 닉네임을 변경하는 방법은 다음과 같이 두 가지이다.

채팅방을 나간 후, 새로운 닉네임으로 다시 들어간다.


채팅방에서 닉네임을 변경한다.


닉네임을 변경할 때는 기존에 채팅방에 출력되어 있던 메시지의 닉네임도 전부 변경된다.

예를 들어, 채팅방에 "Muzi"와 "Prodo"라는 닉네임을 사용하는 사람이 순서대로 들어오면 채팅방에는 다음과 같이 메시지가 출력된다.

"Muzi님이 들어왔습니다."
"Prodo님이 들어왔습니다."

채팅방에 있던 사람이 나가면 채팅방에는 다음과 같이 메시지가 남는다.

"Muzi님이 들어왔습니다."
"Prodo님이 들어왔습니다."
"Muzi님이 나갔습니다."

Muzi가 나간후 다시 들어올 때, Prodo 라는 닉네임으로 들어올 경우 기존에 채팅방에 남아있던 Muzi도 Prodo로 다음과 같이 변경된다.

"Prodo님이 들어왔습니다."
"Prodo님이 들어왔습니다."
"Prodo님이 나갔습니다."
"Prodo님이 들어왔습니다."

채팅방은 중복 닉네임을 허용하기 때문에, 현재 채팅방에는 Prodo라는 닉네임을 사용하는 사람이 두 명이 있다. 이제, 채팅방에 두 번째로 들어왔던 Prodo가 Ryan으로 닉네임을 변경하면 채팅방 메시지는 다음과 같이 변경된다.

"Prodo님이 들어왔습니다."
"Ryan님이 들어왔습니다."
"Prodo님이 나갔습니다."
"Prodo님이 들어왔습니다."

채팅방에 들어오고 나가거나, 닉네임을 변경한 기록이 담긴 문자열 배열 record가 매개변수로 주어질 때, 모든 기록이 처리된 후, 최종적으로 방을 개설한 사람이 보게 되는 메시지를 문자열 배열 형태로 return 하도록 solution 함수를 완성하라.

제한사항
record는 다음과 같은 문자열이 담긴 배열이며, 길이는 1 이상 100,000 이하이다.


다음은 record에 담긴 문자열에 대한 설명이다.


모든 유저는 [유저 아이디]로 구분한다.


[유저 아이디] 사용자가 [닉네임]으로 채팅방에 입장 - "Enter [유저 아이디] [닉네임]" (ex. "Enter uid1234 Muzi")


[유저 아이디] 사용자가 채팅방에서 퇴장 - "Leave [유저 아이디]" (ex. "Leave uid1234")


[유저 아이디] 사용자가 닉네임을 [닉네임]으로 변경 - "Change [유저 아이디] [닉네임]" (ex. "Change uid1234 Muzi")


첫 단어는 Enter, Leave, Change 중 하나이다.


각 단어는 공백으로 구분되어 있으며, 알파벳 대문자, 소문자, 숫자로만 이루어져있다.


유저 아이디와 닉네임은 알파벳 대문자, 소문자를 구별한다.


유저 아이디와 닉네임의 길이는 1 이상 10 이하이다.


채팅방에서 나간 유저가 닉네임을 변경하는 등 잘못 된 입력은 주어지지 않는다.

입출력 예
|record|result|
|------|------|
|["Enter uid1234 Muzi", "Enter uid4567 Prodo","Leave uid1234","Enter uid1234 Prodo","Change uid4567 Ryan"]|["Prodo님이 들어왔습니다.", "Ryan님이 들어왔습니다.", "Prodo님이 나갔습니다.", "Prodo님이 들어왔습니다."]|

입출력 예 설명

입출력 예 #1
문제의 설명과 같다.

## 풀이과정 1

사실 문제를 처음 봤을 때에는 constructor를 사용해서 계속해서 업데이트를 해주면 좋겠다고 생각을 했다.

```python
# User constructor 생성
class User:
    def __init__(self, status, uid, nick):
        self.status = status
        self.uid = uid
        self.nick = nick
    
    def setStatus(self, new_status):
        self.status = new_status
        
    def setNick(self, new_nick):
        self.nick = new_nick

def solution(record):
    users = []
    number = 0
    for m in record:
        # message의 시작 단어에 따라 다르게 알고리즘을 짜줌.
        if m.startswith("Enter"):
            s, u, n = m.split()
            if users:
                t = [user for user in users if user.uid == u]
                if not t:
                    c = User(s, u, n)
                    users.append(c)
                else:
                    t[0].setStatus("Enter")
                    t[0].setNick(n)
            else:
                c = User(s, u, n)
                users.append(c)
        elif m.startswith("Leave"):
            s, u = m.split()
            t = [user for user in users if user.uid ==u]
            if t:
                t[0].setStatus("Leave")
        else:
            s, u, n = m.split()
            t = [user for user in users if user.uid == u]
            if t:
                t[0].setNick(n)
    # 모든 메세지를 통해 유저들을 최신화 시킨 뒤에 output answer생성
    answer = []
    for m in record:
        if m.startswith("Enter"):
            s, u, n = m.split()
            t = [user for user in users if user.uid == u]
            nn = t[0].nick
            output = "{}님이 들어왔습니다.".format(nn)
            answer.append(output)
        elif m.startswith("Leave"):
            s, u = m.split()
            t = [user for user in users if user.uid == u]
            nn = t[0].nick
            output = "{}님이 나갔습니다.".format(nn)
            answer.append(output)
    
    return answer
```

이면.. 풀릴 줄 알았는데 25번 문제부터 timeout이 걸리면서 멘붕..

어떻게 해야 풀릴 수 있을까 생각하다가 dictionary를 사용하기로 마음을 먹었다.

더 가볍게 풀릴 수 있을 것 같았다.

## 풀이과정 2

```python
def solution(record):
    users = []
    number = 0
    for m in record:
        if m.startswith("Enter"):
            s, u, n = m.split()
            if users:
                t = [user for user in users if user['uid'] == u]
                if not t:
                    c = {'status':s, 'uid':u, 'nick':n}
                    users.append(c)
                else:
                    t[0]['status'] = s
                    t[0]['nick'] = n
            else:
                c = {'status':s, 'uid':u, 'nick':n}
                users.append(c)
        elif m.startswith("Leave"):
            s, u = m.split()
            t = [user for user in users if user['uid'] == u]
            if t:
                t[0]['status'] = "Leave"
        else:
            s, u, n = m.split()
            t = [user for user in users if user['uid'] == u]
            if t:
                t[0]['nick'] = n
    answer = []
    for m in record:
        if m.startswith("Enter"):
            s, u, n = m.split()
            t = [user for user in users if user['uid'] == u]
            nn = t[0]['nick']
            output = "{}님이 들어왔습니다.".format(nn)
            answer.append(output)
        elif m.startswith("Leave"):
            s, u = m.split()
            t = [user for user in users if user['uid'] == u]
            nn = t[0]['nick']
            output = "{}님이 나갔습니다.".format(nn)
            answer.append(output)
    
    return answer
```

그런데... 이것도 안 풀린다!! 도대체 25번 문제에 얼마나 많은 레코드들이 들어있는 것인지?

어떻게 해야 더 빨리 할 수 있지??

## 풀이과정 3

그래서 결국 참고하게 된 다른 분의 코드를 약간 수정한 버전..

결국 '마지막'에 어떻게 nick이 남는지가 중요했고
그냥 하나의 dictionary에다가 dict[uid] = nickname로 형태를 정하고
Enter와 Change일 때마다 계속해서 덮어씌우면 되는 것이었다.

```python
def solution(record):
    dic = {}
    answer = []
    record = [i.split(' ') for i in record]
    
    for i in record:
        if i[0] == "Change" and i[1] in dic:
            dic[i[1]] = i[2]
        elif i[0] == "Enter":
            dic[i[1]] = i[2]
    
    for j in record:
        if j[0] == "Enter":
            answer.append("{}님이 들어왔습니다.".format(dic[j[1]]))
        elif j[0] == "Leave":
            answer.append("{}님이 나갔습니다.".format(dic[j[1]]))
            
    return answer
```

재밌어보여서 시작했지만 코테에서 시간초과 걸려본건 처음이라 당황

코테 때 파이썬 쓸 때에는 dictionary를 잘 사용해봐야겠다.
