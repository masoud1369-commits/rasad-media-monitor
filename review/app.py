import json
from dataclasses import dataclass

import streamlit as st


@dataclass(frozen=True)
class Story:
    key: str
    topic: str
    day: str
    headline: str
    prediction: bool


solar = "انرژی خورشیدی"
transit = "حمل‌ونقل شهری"
stories = [
    Story("s1", solar, "شنبه", "تأمین برق مدرسه با پنل‌های خورشیدی", True),
    Story("s2", solar, "یکشنبه", "نمایشگاه عکس خورشید در نگارخانه افتتاح شد", True),
    Story("s3", solar, "دوشنبه", "نیروگاه فتوولتائیک شهر نمونه به شبکه وصل شد", False),
    Story("s4", solar, "سه‌شنبه", "سهم نیروگاه‌های خورشیدی در تأمین برق افزایش یافت", True),
    Story("t1", transit, "شنبه", "ساعت حرکت قطارهای مترو تغییر کرد", True),
    Story("t2", transit, "دوشنبه", "قیمت اتوبوس‌های بین‌شهری اعلام شد", True),
    Story("t3", transit, "دوشنبه", "مسیر تازهٔ دوچرخه در مرکز شهر افتتاح شد", False),
    Story("t4", transit, "چهارشنبه", "خط تازهٔ اتوبوس از میدان مرکزی عبور می‌کند", True),
]


def evaluate(rows, decisions):
    reviewed = [row for row in rows if row.key in decisions]
    hits = sum(row.prediction and decisions[row.key] for row in reviewed)
    alerts = sum(row.prediction for row in reviewed)
    relevant = sum(decisions[row.key] for row in reviewed)
    return {
        "reviewed": len(reviewed),
        "precision": hits / alerts if alerts else None,
        "recall": hits / relevant if relevant else None,
    }


def percent(value):
    return "—" if value is None else f"{value:.0%}"


def export(rows, decisions):
    for row in rows:
        if row.key in decisions:
            yield json.dumps({
                "id": row.key,
                "query": row.topic,
                "document": row.headline,
                "relevant": decisions[row.key],
                "baseline": row.prediction,
            }, ensure_ascii=False)


st.set_page_config(page_title="Rasad · Relevance review", layout="centered")
st.title("رصد | ارزیابی ارتباط تیتر با موضوع")
st.caption("AI Trainer · هشت تیتر ساختگی و پیش‌بینی‌های از پیش تعیین‌شده")
decisions = st.session_state.setdefault("decisions", {})
topic = st.selectbox("موضوع", [solar, transit])
rows = [story for story in stories if story.topic == topic]
stats = evaluate(rows, decisions)
reviewed, precision, recall = st.columns(3)
reviewed.metric("بازبینی شده", f"{stats['reviewed']} / {len(rows)}")
precision.metric("Precision", percent(stats["precision"]))
recall.metric("Recall", percent(stats["recall"]))
st.caption("محاسبه فقط بر اساس تیترهای بررسی‌شدهٔ موضوع فعلی است. خط تیره یعنی مخرج صفر است.")
st.bar_chart({row.day: [sum(other.day == row.day and decisions.get(other.key, False)
                           for other in rows)] for row in rows}, stack=False)
only_errors = st.checkbox("فقط اختلاف‌های برچسب و پیش‌بینی")
visible = [row for row in rows if not only_errors or (
    row.key in decisions and decisions[row.key] != row.prediction
)]
if not visible:
    st.info("برای این موضوع اختلافی ثبت نشده است.")

for row in visible:
    with st.container(border=True):
        st.write(row.headline)
        choice = decisions.get(row.key)
        if choice is not None:
            st.caption("نظر بازبین: " + ("مرتبط" if choice else "نامرتبط")
                       + " · پیش‌بینی: " + ("مرتبط" if row.prediction else "نامرتبط"))
        positive, negative, undo = st.columns(3)
        if positive.button("مرتبط", key="yes-" + row.key):
            decisions[row.key] = True
            st.rerun()
        if negative.button("نامرتبط", key="no-" + row.key):
            decisions[row.key] = False
            st.rerun()
        if undo.button("لغو نظر", key="undo-" + row.key, disabled=choice is None):
            decisions.pop(row.key, None)
            st.rerun()

lines = list(export(rows, decisions))
st.download_button("دریافت برچسب‌های موضوع فعلی", "\n".join(lines),
                   file_name="rasad-labels.jsonl", mime="application/jsonl", disabled=not lines)
