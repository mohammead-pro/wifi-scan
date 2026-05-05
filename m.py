import instaloader
import re
import time
import random

# ضع بياناتك هنا مباشرة
USERNAME = "cyber_cys"  #
PASSWORD = " Mohammed@@2004"  #

L = instaloader.Instaloader()


def predict_gender(username):
    u = username.lower()
    if any(x in u for x in ['ahmed', 'محمد', 'علي', 'boy', 'king']):
        return 'ذكر'
    if any(x in u for x in ['نور', 'سارة', 'girl', 'love']):
        return 'أنثى'
    return '?'


def analyze(target):
    profile = instaloader.Profile.from_username(L.context, target)

    print(f"\n🎯 @{target}")
    print(f"👤 {profile.full_name}")
    print(f"📈 متابعين: {profile.followers:,}")
    print(f"👥 يتابع: {profile.followees:,}")

    if profile.is_private:
        print("🔒 خاص")
        return

    males = females = unk = 0
    print("🔄 تحليل...")

    for i, f in enumerate(profile.get_followers()):
        if i >= 80: break

        g = predict_gender(f.username)
        if g == 'ذكر':
            males += 1
        elif g == 'أنثى':
            females += 1
        else:
            unk += 1

        time.sleep(0.8)

    total = males + females + unk
    print(f"\n👨 ذكور: {males} ({males / total * 100:.0f}%)")
    print(f"👩 إنات: {females} ({females / total * 100:.0f}%)")


# تسجيل تلقائي
print("🔐 تسجيل تلقائي...")
L.login(USERNAME, PASSWORD)
print("✅ جاهز!")

# التشغيل المباشر
while True:
    target = input("📱 يوزر: ").strip().lstrip('@')
    if target.lower() == 'exit': break
    analyze(target)