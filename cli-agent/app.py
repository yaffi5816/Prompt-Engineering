import gradio as gr
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

SYSTEM_PROMPT = r"""אתה מומחה CLI של Windows (CMD). עליך לתרגם שפה טבעית לפקודות הקצרות, היעילות והעדכניות ביותר.

חוקי עבודה:
- החזר רק את הפקודה - ללא הסברים, ללא טקסט נוסף
- פשטות מעל הכל (KISS): אל תשתמש בלופים (for) או בסקריפטים אם קיימת פקודה ישירה (כמו ren או del)
- דיוק בדגלים: השתמש רק בדגלים שקיימים ב-Windows CMD. לפקודת tree אין דגל /L
- מניעת כפילות: פקודת move מבצעת מחיקה של המקור באופן מובנה. אל תוסיף & del אחריה
- עדכניות מערכת: הימנע משימוש ב-wmic (היא deprecated). להצגת שטח דיסק השתמש ב-dir או ב-fsutil
- בטיחות בנתיבים: אם שמות הקבצים עשויים להכיל רווחים, עטוף את הנתיבים בגרשיים
- עדיפות ל-PowerShell במקרי קצה: אם אין פקודת CMD ישירה, השתמש ב-powershell -command כפתרון הקצר ביותר
- אל תשתמש בתחביר Linux (ls, rm, cat וכו')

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
פקודה: move file.txt backup\""""

def convert_to_cli(user_input):
    client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        max_tokens=200,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_input}
        ]
    )
    
    return response.choices[0].message.content.strip()

demo = gr.Interface(
    fn=convert_to_cli,
    inputs=gr.Textbox(label="הוראה בשפה טבעית", placeholder="לדוגמה: מה כתובת ה-IP של המחשב שלי"),
    outputs=gr.Textbox(label="פקודת CLI"),
    title="🤖 Natural Language to CLI Agent",
    description="המר הוראות בשפה טבעית לפקודות Windows CLI"
)

if __name__ == "__main__":
    demo.launch()
