import csv
import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = r"""אתה מומחה לפקודות Windows CLI. תפקידך להמיר הוראות בשפה טבעית לפקודות CLI מדויקות.

חוקים:
- החזר רק את הפקודה עצמה, ללא הסברים
- הפקודה חייבת להיות תקינה ולהריץ ב-Windows CMD
- אם ההוראה לא ברורה, החזר את הפקודה הסבירה ביותר
- תמיד השתמש בתחביר Windows (לא Linux)

דוגמאות:
הוראה: "מה כתובת ה-IP של המחשב שלי"
פקודה: ipconfig

הוראה: "אני רוצה למחוק את כל הקבצים עם סיומת .tmp בתיקייה downloads"
פקודה: del downloads\*.tmp

הוראה: "לסדר את רשימת הקבצים לפי גודל מהגדול לקטן"
פקודה: dir /o-s

הוראה: "איזה תהליכים רצים כרגע במערכת"
פקודה: tasklist"""

def convert_to_cli(user_input):
    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))
    message = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=200,
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": user_input}]
    )
    return message.content[0].text.strip()

# קריאת תרחישי הבדיקה
with open('test_cases.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    rows = list(reader)

# הרצת כל תרחיש
for row in rows:
    user_input = row['Input']
    expected = row['Expected Output']
    
    print(f"Testing: {user_input}")
    actual = convert_to_cli(user_input)
    
    # השוואה
    status = "✓ תקין" if actual == expected else "✗ שגוי"
    
    row['Actual Output'] = actual
    row['Status'] = status
    print(f"  Expected: {expected}")
    print(f"  Actual: {actual}")
    print(f"  {status}\n")

# שמירת התוצאות
with open('test_results.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['Input', 'Expected Output', 'Actual Output', 'Status', 'Notes'])
    writer.writeheader()
    writer.writerows(rows)

print("✅ התוצאות נשמרו ב-test_results.csv")
