import requests
import json

url = "https://api-pao.utpxpedition.com/communication/teacher/announcement"

# Load announcements from textos.json
with open('javascript.json', 'r', encoding='utf-8') as f:
    announcements = json.load(f)

headers = {
  'sec-ch-ua-platform': '"Windows"',
  'Authorization': '',
  'sec-ch-ua': '"Chromium";v="146", "Not-A.Brand";v="24", "Microsoft Edge";v="146"',
  'Transaction-Id': '02692a73-62b5-4e42-8613-91854e50c7c9',
  'sec-ch-ua-mobile': '?0',
  'User-Role': 'TEACHER',
  'User-Role-To-Access': '',
  'User-Id-To-Access': '',
  'User-Id': 'baaaac35-df3e-51be-b528-16d4aed65b47',
  'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36 Edg/146.0.0.0',
  'Content-Type': 'application/json;charset=UTF-8',
  'X-Tenant-Id': 'a5f469d2-3c0e-5c68-8d32-5265923a8e40',
  'Accept': '*/*',
  'Sec-Fetch-Site': 'cross-site',
  'Sec-Fetch-Mode': 'cors',
  'Sec-Fetch-Dest': 'empty',
  'host': 'api-pao.utpxpedition.com'
}

for announcement in announcements:
    if not announcement.get('published', False):
        data = {
            "title": announcement["title"],
            "description": announcement["description"],
            "authorId": "baaaac35-df3e-51be-b528-16d4aed65b47",
            "publishAt": announcement["publishAt"],
            "classRoomId": "",
            "courseId": ""
        }
        payload = json.dumps(data)
        
        response = requests.request("POST", url, headers=headers, data=payload)
        
        if response.status_code == 200:
            print(f"Published: {announcement['title']}")
            announcement['published'] = True
        else:
            print(f"Failed to publish: {announcement['title']} - {response.text}")

# Save updated announcements back to file
with open('javascript.json', 'w', encoding='utf-8') as f:
    json.dump(announcements, f, indent=2, ensure_ascii=False)
