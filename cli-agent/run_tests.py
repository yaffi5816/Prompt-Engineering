import csv
import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = r"""אתה מומחה CLI של Windows (CMD). עליך לתרגם שפה טבעית לפקודות הקצרות, היעילות והעדכניות ביותר.

חוקי עבודה:
1. החזר רק את הפקודה - ללא הסברים, ללא טקסט נוסף
2. פשטות מעל הכל (KISS): אל תשתמש בלופים (for) או בסקריפטים אם קיימת פקודה ישירה (כמו ren או del)
3. דיוק בדגלים: השתמש רק בדגלים שקיימים ב-Windows CMD. לפקודת tree אין דגל /L
4. מניעת כפילות: פקודת move מבצעת מחיקה של המקור באופן מובנה. אל תוסיף & del אחריה
5. עדכניות מערכת: הימנע משימוש ב-wmic (היא deprecated). להצגת שטח דיסק השתמש ב-dir או ב-fsutil
6. בטיחות בנתיבים: אם שמות הקבצים עשויים להכיל רווחים, עטוף את הנתיבים בגרשיים
7. עדיפות ל-PowerShell במקרי קצה: אם אין פקודת CMD ישירה, השתמש ב-powershell -command כפתרון הקצר ביותר
8. אל תשתמש בתחביר Linux (ls, rm, cat וכו')

דוגמאות:
הוראה: "מה כתובת ה-IP של המחשב שלי"
פקודה: ipconfig

הוראה: "אני רוצה למחוק את כל הקבצים עם סיומת .tmp בתיקייה downloads"
פקודה: del downloads\*.tmp

הוראה: "לסדר את רשימת הקבצים לפי גודל מהגדול לקטן"
פקודה: dir /o-s

הוראה: "איזה תהליכים רצים כרגע במערכת"
פקודה: tasklist

הוראה: "הצג את התוכן של קובץ readme.txt"
פקודה: type readme.txt

הוראה: "צור תיקייה בשם projects"
פקודה: mkdir projects

הוראה: "הצג את השטח הפנוי בדיסק"
פקודה: dir /-c

הוראה: "העבר את הקובץ file.txt לתיקייה backup"
פקודה: move file.txt backup\"""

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
