import sqlite3
from contextlib import closing
from datetime import date, timedelta
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="心情日记", page_icon="🌱")
st.title("🌱 心情日记")
today = date.today()
days = [(today - timedelta(days=i)).isoformat() for i in reversed(range(7))]
chosen = st.date_input("记录日期", value=today, max_value=today).isoformat()

with closing(sqlite3.connect(Path(__file__).with_name("moods.sqlite3"))) as db:
    db.execute("""CREATE TABLE IF NOT EXISTS moods (
        day TEXT PRIMARY KEY, score INTEGER CHECK(score BETWEEN 1 AND 5), note TEXT
    )""")
    old = db.execute("SELECT score, note FROM moods WHERE day=?", (chosen,)).fetchone()
    with st.form("entry-" + chosen):
        score = st.slider("这一天心情怎么样？", 1, 5, old[0] if old else 3, key="score-"+chosen)
        st.caption("1 很低落　·　2 有点累　·　3 平静　·　4 开心　·　5 很棒")
        note = st.text_input("用一句话记下这一天", old[1] if old else "",
                             placeholder="傍晚散步时，遇见了一只橘猫。", max_chars=160, key="note-"+chosen)
        if st.form_submit_button("更新记录" if old else "保存记录", type="primary"):
            with db:
                db.execute("INSERT OR REPLACE INTO moods VALUES (?, ?, ?)", (chosen, score, note.strip()))
            st.session_state.saved = chosen
            st.rerun()
    if st.session_state.pop("saved", None) == chosen:
        st.success(f"{chosen} 的心情已保存")
    records = {d: (s, n) for d, s, n in db.execute(
        "SELECT day, score, note FROM moods WHERE day BETWEEN ? AND ?", (days[0], days[-1]))}

st.subheader("最近 7 天")
st.caption(f"{days[0]} 至 {days[-1]}　·　已记录 {len(records)} / 7 天　·　空白表示未记录")
labels = [d[5:].replace("-", "/") for d in days]
rows = [{"日期": label, "心情": records.get(d, (None,))[0]} for d, label in zip(days, labels)]
st.vega_lite_chart({
    "data": {"values": rows},
    "height": 190,
    "mark": {"type": "line", "point": {"filled": True, "size": 90}, "color": "#299783"},
    "encoding": {
        "x": {"field": "日期", "type": "ordinal", "sort": labels, "title": None,
              "scale": {"domain": labels}, "axis": {"labelAngle": 0}},
        "y": {"field": "心情", "type": "quantitative", "title": "分数",
              "scale": {"domain": [0.8, 5.2]}, "axis": {"values": [1, 2, 3, 4, 5]}},
        "tooltip": [{"field": "日期", "type": "ordinal"}, {"field": "心情", "type": "quantitative"}]
    }
}, width="stretch")
if not records:
    st.info("保存第一条记录后，图上就会出现一个点。可以选择过去的日期补记。")
for day in reversed(days):
    if day in records:
        value, sentence = records[day]
        st.markdown(f"**{day}　·　{value} 分**")
        if sentence:
            st.text(sentence)
