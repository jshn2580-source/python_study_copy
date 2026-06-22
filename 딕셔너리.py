그린컴퓨터파이썬훈련={

}

그린컴퓨터파이썬훈련["훈련명"] = "파이썬시각화"
그린컴퓨터파이썬훈련["시간"] = "오후 7시"
그린컴퓨터파이썬훈련["훈련명"] = "파이썬기초 훈련 및  시각화"
# print(그린컴퓨터파이썬훈련)

combind_data = {}

for key, value in 그린컴퓨터파이썬훈련.items():
    combind_data[key] = value
    
# print(f"잘 옮겨졌나??? {combind_data}")

user_profile = {
    "name": "홍길동",
    "age": 30,
    "skills": ["Python", "Web"]
}

# 조회 예시
print(user_profile["name"])  # 출력: 홍길동

user_profile["home"] = "신도림"
user_profile["age"] += 10;   
# user_profile["skills"] += "App"
user_profile["skills"].append("App")

print(user_profile)

for i in range(1, 51):
    if i % 2 == 0:
        print(i)

