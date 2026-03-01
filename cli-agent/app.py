import gradio as gr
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

demo = gr.Interface(
    fn=convert_to_cli,
    inputs=gr.Textbox(label="הוראה בשפה טבעית", placeholder="לדוגמה: מה כתובת ה-IP של המחשב שלי"),
    outputs=gr.Textbox(label="פקודת CLI"),
    title="🤖 Natural Language to CLI Agent",
    description="המר הוראות בשפה טבעית לפקודות Windows CLI"
)

if __name__ == "__main__":
    demo.launch()
