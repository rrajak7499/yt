import requests
import time
import json
import random

# --- URLs ---
ANSWER_URL = "https://api.schoolinnovationmarathon.org/api/v1/quiz/VTJGc2RHVmtYMS9VRC92TEtkaU9ZTG1JZjhOQnQ1VWdadExwdWlwK2lYcz0=/response?Data=VTJGc2RHVmtYMTk5UGhDS3gyeGN1aTFwckpHQUNORzl4aFJENTV4VDlpYUV6KzBVTllKeUFGS1VzS2xlZGhMdWJ3alFiZS95OXRMWFNxdkZiMk9PN3c9PQ=="
NEXT_URL = "https://api.schoolinnovationmarathon.org/api/v1/quiz/VTJGc2RHVmtYMSs3T09Scnc0cWQ4Wk9LY3lsRVdYY204Qm5BSFl0Y0g1VT0=/nextQuestion?Data=VTJGc2RHVmtYMS92ZmQwMkxVYzdoRHhDNnhQS3A4SmRUaVcySFhxVlNHVEs4WHhUOU5oOEhBLzBMb2I4ME1yejdBK0J1TEJHQXk3TWM0WjlKUzhUMUE9PQ=="
PROGRESS_URL = "https://api.schoolinnovationmarathon.org/api/v1/userTopicProgress?Data=VTJGc2RHVmtYMThXeTFwTzRLelI4Rzh0ZkJoV1Y3U3pkZWJvN3lndTc1cz0="

# --- Answers as dictionary keyed by quiz_question_id ---
data_list = {
    {"quiz_question_id": 1, "selected_option": "Yes, it was fun and we learnt a lot", "attempts": 1},
    {"quiz_question_id": 2, "selected_option": "Increase in disasters like floods{{}}Poor air quality and health issues{{}}Increase in heat and forest fires{{}}Damages crops and increase in food scarcity", "attempts": 1},
    {"quiz_question_id": 3, "selected_option": "Eco-Friendly wall paint that absorbs pollution{{}}A device that stops too much watering of fields", "attempts": 1},
    {"quiz_question_id": 4, "selected_option": "Farmers", "attempts": 1},
    {"quiz_question_id": 5, "selected_option": "Protect Land, Plants & Animals", "attempts": 1},
    {"quiz_question_id": 6, "selected_option": "Uses solar energy{{}}Bag is made of old used plastic", "attempts": 1},
    {"quiz_question_id": 7, "selected_option": "Finding ways to use resources carefully", "attempts": 1},
    {"quiz_question_id": 8, "selected_option": "SDG's helps us to take care of each other and protect the planet for future generations.", "attempts": 1},
    {"quiz_question_id": 9, "selected_option": "Understand different problems in the community", "attempts": 1},
    {"quiz_question_id": 10, "selected_option": "Social Innovation is a new idea to solve a problem faced by a group of people{{}}Social Innovations make people's lives better by reducing problems{{}}A device that can provide clean drinking water at a low cost is an example of Social Innovation", "attempts": 1}
    {"quiz_question_id": 21, "selected_option": "Yes, it was fun and we learnt a lot", "attempts": 1},
    {"quiz_question_id": 22, "selected_option": "can help us understand the problem better{{}}have faced or solved the same problem before{{}}have knowledge or authority to solve the problem", "attempts": 1},
    {"quiz_question_id": 23, "selected_option": "A-2\nB-3\nC-1", "attempts": 1},
    {"quiz_question_id": 24, "selected_option": "Not washing their hands regularly", "attempts": 1},
    {"quiz_question_id": 25, "selected_option": "Causes and Effects are exchanged", "attempts": 1},
    {"quiz_question_id": 26, "selected_option": "Nurse", "attempts": 1},
    {"quiz_question_id": 27, "selected_option": "They could be solving something that is not really the main problem{{}}They will not solve the root cause and the problem wil not be compeltely solved{{}}Effects of the problem will continue to increase and they won't reach their desired goal", "attempts": 1},
    {"quiz_question_id": 28, "selected_option": "Why are people buying bottles?", "attempts": 1},
    {"quiz_question_id": 29, "selected_option": "Desired State (or goal)", "attempts": 1},
    {"quiz_question_id": 30, "selected_option": "Current State{{}}Desired State (or goal){{}}Cause(s){{}}Effect(s)", "attempts": 1}
    {"quiz_question_id": 31, "selected_option": "Yes, it was fun and we learnt a lot", "attempts": 1},
    {"quiz_question_id": 32, "selected_option": "Product", "attempts": 1},
    {"quiz_question_id": 33, "selected_option": "A-3\nB-2\nC-4\nD-1", "attempts": 1},
    {"quiz_question_id": 34, "selected_option": "Process", "attempts": 1},
    {"quiz_question_id": 35, "selected_option": "Some problems may have both types and some may have only one type.", "attempts": 1},
    {"quiz_question_id": 36, "selected_option": "A-1\nB-3\nC-4\nD-2", "attempts": 1},
    {"quiz_question_id": 37, "selected_option": "Discuss in group and select one", "attempts": 1},
    {"quiz_question_id": 38, "selected_option": "Forest officer{{}}Tribal community chief", "attempts": 1},
    {"quiz_question_id": 39, "selected_option": "Use old plastic buckets so that it is lighter to carry", "attempts": 1},
    {"quiz_question_id": 40, "selected_option": "Electric Based", "attempts": 1}
    {"quiz_question_id": 41, "selected_option": "Yes, it was fun and we learnt a lot", "attempts": 1},
    {"quiz_question_id": 42, "selected_option": "Find old & reusable materials from surroundings{{}}Use natural resources like stick instead of pipe", "attempts": 1},
    {"quiz_question_id": 43, "selected_option": "A-3\nB-2\nC-4\nD-1", "attempts": 1},
    {"quiz_question_id": 44, "selected_option": "Mock-up", "attempts": 1},
    {"quiz_question_id": 45, "selected_option": "Storyboard", "attempts": 1},
    {"quiz_question_id": 46, "selected_option": "B", "attempts": 1},
    {"quiz_question_id": 47, "selected_option": "Paper", "attempts": 1},
    {"quiz_question_id": 48, "selected_option": "Gardeners{{}}Farmers", "attempts": 1},
    {"quiz_question_id": 49, "selected_option": "Changing the materials used", "attempts": 1},
    {"quiz_question_id": 50, "selected_option": "Explored the problem", "attempts": 1}
}


progress_data = {"user_id": "3157320", "course_topic_id": "30", "status": "Completed"}

headers = {
    'Accept': 'application/json, text/plain, */*',
    'Accept-Language': 'en-US,en;q=0.9',
    'Authorization': 'Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjozMTU3Mjc2LCJ1c2VybmFtZSI6IlNJTTUwNDk0NiIsImZ1bGxfbmFtZSI6IlRFQU0gU09OSSIsInN0YXR1cyI6IkFDVElWRSIsInJvbGUiOiJURUFNIiwiaXNfbG9nZ2VkaW4iOiJZRVMiLCJsYXN0X2xvZ2luIjoiMjAyNS0xMC0xM1QxMToxMDozNy4wMDBaIiwiY3JlYXRlZF9ieSI6bnVsbCwiY3JlYXRlZF9hdCI6IjIwMjUtMTAtMTNUMDc6Mzg6MzQuMDAwWiIsInVwZGF0ZWRfYnkiOm51bGwsInVwZGF0ZWRfYXQiOiIyMDI1LTEwLTEzVDExOjEwOjM3LjAwMFoiLCJpYXQiOjE3NjA0OTQ1NDUsImV4cCI6MTc2MDc1Mzc0NX0.jTRcmHFCvEYOwjryqStfFwQKej7GRJu6ezliTaUR2Pw',
    'Connection': 'keep-alive',
    'Content-Type': 'application/json',
    'Origin': 'https://schoolinnovationmarathon.org',
    'Referer': 'https://schoolinnovationmarathon.org/',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36'
}

answered_ids = set()

def send_answer(question):
    """Send answer to quiz API"""
    print(f"\n📤 Sending answer for quiz_question_id={question['quiz_question_id']}...")
    res = requests.post(ANSWER_URL, headers=headers, data=json.dumps(question))
    if res.status_code == 200:
        print(f"✅ Answer sent successfully for {question['quiz_question_id']}")
        try:
            print(json.dumps(res.json(), indent=2, ensure_ascii=False))
        except:
            print(res.text)
        return True
    else:
        print(f"⚠️ Failed to send answer ({res.status_code}): {res.text}")
        return False

def get_next_question():
    """Fetch next question"""
    res = requests.get(NEXT_URL, headers=headers, params={"Data": "VTJGc2RHVmtYMThVMnA2SEJLVW9JRjZhZ2xyVzVvOG5WdTIzVVZQTXlnMjRtaHc5R0RONzBXZlV4ZGZveTBtakRZK3ZteEErQklPVXg5elZENTFDZ0E9PQ=="})

    if res.status_code == 200:
        try:
            data = res.json()
            if data.get("status_type") == "success" and data.get("data"):
                next_q = data["data"][0]
                print(f"➡️ Next question received: ID {next_q['quiz_question_id']} (Q{next_q['question_no']})")
                return next_q
        except Exception as e:
            print(f"Error parsing next question: {e}")
    else:
        print(f"⚠️ Failed to fetch next question: {res.status_code}")
    return None

# def update_progress():
#     """Mark topic as completed"""
#     print("\n📦 Updating topic progress...")
#     # res = requests.post(PROGRESS_URL, headers=headers, data=json.dumps(progress_data))
#     # print(f"Progress update response: {res.status_code} - {res.text}\n")

answered_ids = set()
retry_counter = {}  # keep track of retries per question

while True:
    next_q = get_next_question()
    if not next_q:
        print("✅ No more questions found.")
        break

    qid = next_q["quiz_question_id"]

    if qid in data_list:
        if qid not in retry_counter:
            retry_counter[qid] = 0

        if retry_counter[qid] < 3:  # try up to 3 times
            success = send_answer(data_list[qid])
            retry_counter[qid] += 1
            if success:
                answered_ids.add(qid)
        else:
            print(f"❌ Skipping question {qid} after 3 retries")
    else:
        print(f"⚠️ No matching answer found for question_id {qid}")

    time.sleep(random.uniform(1.5, 3.0))