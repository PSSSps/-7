import requests
import random
import binascii
import os
import uuid
import time
import re
from urllib.parse import urlencode
from MedoSigner import Argus, Gorgon, md5, Ladon

R = '\x1b[1;31m'
G = '\x1b[1;32m'
K = '\x1b[2;35m'
a16 = '\x1b[38;5;48m'
a1 = '\x1b[1;31m'

art = """
▒
────────────█───────────────█
────────────██─────────────██
─────────────███████████████
────────────█████████████████
───────────███████████████████
──────────████──█████████──████
─────────███████████████████████
────────█████████████████████████
────────█████████████████████████
───███──▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒▒──███
──█████─█████████████████████████─█████
──█████─████████████████──███████─█████
──█████─██████────────█──█────███─█████
──█████─█████─▓▓▓▓▓▓▓█──█▓▓─▓─███─█████
──█████─███─█─▓▓▓▓▓▓█──█▓▓─▓▓─███─█████
──█████─██──█─▓▓▓▓▓█──█▓▓─▓▓▓─███─█████
──█████─███─█─▓▓▓▓█──█▓▓─▓▓▓▓─███─█████
──█████─█████────█──█─────────███─█████
──█████─█████████──██████████████─█████
───███──████████──███████████████──███
────────█████████████████████████
─────────███████████████████████
──────────█████████████████████
─────────────██████───██████
─────────────██████───██████
─────────────██████───██████
─────────────██████───██████
──────────────████─────████
@𝑵𝑻𝑩𝒈𝒈
╭━━━┳━━━╮
┃╭━╮┃╭━╮┃
┃╰━╯┃╰━━╮
┃╭━━┻━━╮┃
┃┃╱╱┃╰━╯┃
╰╯╱╱╰━━━╯
"""

print(G + art)
print(a1 + '  𝑷𝑺  TikTok season   ')

class TikTok:

    def __init__(self, sessionid: str) -> None:
        self.sessionid = sessionid
        self.base_url = 'https://api22-normal-c-alisg.tiktokv.com'
        self.headers = {
            'User-Agent': 'com.zhiliaoapp.musically.gp/380602 (Linux; U; Android 12; ar_IQ; SO-51A; Build/58.2.B.0.520;tt-ok/3.12.13.32-ul)',
            'Cookie': f'sessionid={sessionid}'
        }
        self.params = {
            'iid': str(random.randint(1, 10000000000000000000)),
            'openudid': str(binascii.hexlify(os.urandom(8)).decode()),
            'cdid': str(uuid.uuid4()),
            'device_id': str(random.randint(1, 10000000000000000000)),
            'region': 'IQ',
            'aid': '1340'
        }

    def _sign(self, params, payload: str = None, sec_device_id: str = '', aid: int = 567753,
              license_id: int = 1611921764, sdk_version_str: str = '2.3.1.i18n', sdk_version: int = 2,
              platform: int = 19, unix: int = None):
        x_ss_stub = md5(payload.encode('utf-8')).hexdigest() if payload else None
        unix = int(time.time()) if not unix else unix
        return Gorgon(params, unix, payload, self.headers.get('Cookie')).get_value() | {
            'x-ladon': Ladon.encrypt(unix, license_id, aid),
            'x-argus': Argus.get_sign(params, x_ss_stub, unix, platform=platform, aid=aid,
                                      license_id=license_id, sec_device_id=sec_device_id,
                                      sdk_version=sdk_version_str, sdk_version_int=sdk_version)
        }

    def send(self, comment: str, aweme_id: int) -> bool:
        url = f'{self.base_url}/lite/v2/comment/publication/'
        params = self.params.copy()
        headers = self.headers.copy()
        params.update({'version_name': '38.6.2'})
        data = {'aweme_id': int(aweme_id), 'text': str(comment)}
        signature = self._sign(urlencode(params), urlencode(data))
        headers.update({'x-argus': signature['x-argus'], 'x-gorgon': signature['x-gorgon'],
                        'x-khronos': signature['x-khronos'], 'x-ladon': signature['x-ladon']})
        try:
            response = requests.post(url, params=params, data=data, headers=headers).json()
            return response.get('status_msg') == 'Comment sent successfully'
        except Exception:
            return False

def extract_aweme_id(video_url: str):
    """تحويل الرابط المختصر إلى الرابط الكامل واستخراج aweme_id"""
    try:
        resp = requests.head(video_url, allow_redirects=True)
        full_url = resp.url
    except Exception:
        full_url = video_url

    match = re.search(r'/video/(\d+)', full_url)
    if match:
        return match.group(1)
    return None

if __name__ == '__main__':
    try:
        session_count = int(input(K + '\n كم عدد السيشنات التي تريد إدخالها؟ → '))
    except:
        session_count = 1

    sessions = []
    for i in range(1, session_count + 1):
        sid = input(f"\nضع session رقم {i} → ")
        comment = input(f"ضع التعليق الخاص بالsession رقم {i} → ")
        sessions.append({'tiktok': TikTok(sid), 'comment': comment})

    try:
        video_count = int(input("\nكم عدد الفيديوهات التي تريد التعليق عليها؟ → "))
    except:
        video_count = 1

    video_list = []
    for i in range(1, video_count + 1):
        url = input(f"ضع رابط الفيديو رقم {i} :→ ")
        aweme_id = extract_aweme_id(url)
        if aweme_id:
            try:
                repeat_count = int(input(f"كم مرة تريد التعليق على الفيديو رقم {i}؟ → "))
            except:
                repeat_count = 1
            video_list.append({'aweme_id': aweme_id, 'repeat': repeat_count})
        else:
            print("❌ الرابط غير صالح، سيتم تخطي هذا الفيديو")

    print("\nبدء التعليقات بالتناوب بين السيشنات...\n")

    for video in video_list:
        aweme_id = video['aweme_id']
        for i in range(video['repeat']):
            session_index = i % len(sessions)  # التبديل بين السيشنات
            tiktok_instance = sessions[session_index]['tiktok']
            comment = sessions[session_index]['comment']
            success = tiktok_instance.send(comment, aweme_id)
            if success:
                print(a16 + f'تم التعليق: {comment} √ على الفيديو {aweme_id} بواسطة session {session_index + 1}')
            else:
                print(f'❌ فشل التعليق على الفيديو {aweme_id} بواسطة session {session_index + 1}')
            time.sleep(3)  # تعليق كل 3 ثواني
    print("\n✔ انتهت عملية التعليقات لكل الفيديوهات!")
    
    
#تم الانتهاء من التطوير الادات رقم 87 موجوده في ملفات تلجرام java